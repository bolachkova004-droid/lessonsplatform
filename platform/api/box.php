<?php
// «Почтовый ящик» Iris School: хранит последние зашифрованные сообщения платформы (ответы ученика, прогресс,
// комментарии преподавателя) — та же схема, что «retained» у серверов связи, но на своём хостинге.
// Ящик не умеет читать сообщения: они зашифрованы ещё в браузере (ключ есть только у ученика и преподавателя).
//   GET  box.php?ping=1                     → {"ok":1}
//   GET  box.php?t=<тема>[&t=…][&since=мс]  → [{"t":тема,"p":текст,"u":мс}, …]  (тема может кончаться на /+ или /#)
//   POST box.php  {"t":тема,"p":текст}       → {"ok":1}
//
// Защита от посторонних (у ящика нет паролей — темы выводятся из личных ссылок):
// - удалять сообщения нельзя никому;
// - у каждой темы хранятся две последние версии: если кто-то запишет поверх мусор, настоящая версия остаётся,
//   а мусор платформа отбрасывает сама (он не расшифровывается);
// - общий объём ящика и число тем ограничены — хостинг не переполнится;
// - с одного адреса за час можно записать ограниченное число раз и ограниченный объём.
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');

const MAX_PAYLOAD = 300000;               // одно сообщение
const MAX_TOPICS = 5000;                  // всего тем
const MAX_TOTAL = 200 * 1024 * 1024;      // всего на диске
const KEEP = 2;                           // версий у темы
const RATE_WRITES = 3000;                 // записей с одного адреса за час
const RATE_BYTES = 40 * 1024 * 1024;      // объём с одного адреса за час
const TOPIC = '#^iris-school(-test)?/v1/[A-Za-z0-9_\-./]{1,300}$#';
// файлы — .php с «exit» в начале: даже если сервер отдаёт папку напрямую, открыть их по адресу нельзя
const GUARD = "<?php exit; ?>\n";

$dir = __DIR__ . '/data';
$meta = $dir . '/meta';
if (!is_dir($meta)) {
    @mkdir($meta, 0700, true);
    @file_put_contents($dir . '/.htaccess', "Require all denied\n");
    @file_put_contents($dir . '/index.html', '');
}

function fail($code, $msg) { http_response_code($code); echo json_encode(['error' => $msg]); exit; }
function path_for($dir, $t) { return $dir . '/' . sha1($t) . '.php'; }
function load($f) {
    $raw = @file_get_contents($f);
    if ($raw === false) return null;
    if (strpos($raw, GUARD) === 0) $raw = substr($raw, strlen(GUARD));
    $m = json_decode($raw, true);
    if (!is_array($m)) return null;
    if (isset($m['p']) && !isset($m['v'])) $m = ['t' => $m['t'] ?? '', 'v' => [['p' => $m['p'], 'u' => (int) ($m['u'] ?? 0)]]]; // старый формат — одна версия
    return $m;
}
function save($f, $m) {
    $tmp = $f . '.' . bin2hex(random_bytes(4)) . '.tmp';
    if (file_put_contents($tmp, GUARD . json_encode($m)) === false) return false;
    return rename($tmp, $f);
}
function matches($pattern, $t) {
    if (substr($pattern, -2) === '/#') return strpos($t, substr($pattern, 0, -1)) === 0;
    if (substr($pattern, -2) === '/+') { $p = substr($pattern, 0, -1); return strpos($t, $p) === 0 && strpos(substr($t, strlen($p)), '/') === false && strlen($t) > strlen($p); }
    return $pattern === $t;
}
// сколько занято: считается один раз, дальше обновляется при каждой записи
function usage($dir, $meta) {
    $u = load($meta . '/usage.php');
    if (is_array($u) && isset($u['bytes'], $u['topics'])) return $u;
    $u = ['bytes' => 0, 'topics' => 0];
    foreach (glob($dir . '/*.php') as $f) { $u['bytes'] += filesize($f); $u['topics']++; }
    return $u;
}

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $raw = file_get_contents('php://input', false, null, 0, MAX_PAYLOAD + 2000);
    $m = json_decode($raw, true);
    if (!is_array($m) || !isset($m['t']) || !is_string($m['t']) || !preg_match(TOPIC, $m['t'])) fail(400, 'topic');
    $p = isset($m['p']) && is_string($m['p']) ? $m['p'] : '';
    if ($p === '') fail(403, 'delete not allowed');
    if (strlen($p) > MAX_PAYLOAD) fail(413, 'too large');

    $lock = fopen($meta . '/.lock', 'c');
    if (!$lock || !flock($lock, LOCK_EX)) fail(503, 'busy');

    // ограничение с одного адреса
    $rf = $meta . '/rate-' . sha1($_SERVER['REMOTE_ADDR'] ?? '') . '.php';
    $hour = (int) floor(time() / 3600);
    $r = load($rf);
    if (!is_array($r) || ($r['h'] ?? 0) !== $hour) $r = ['h' => $hour, 'n' => 0, 'b' => 0];
    if ($r['n'] + 1 > RATE_WRITES || $r['b'] + strlen($p) > RATE_BYTES) fail(429, 'slow down');
    $r['n']++; $r['b'] += strlen($p);
    save($rf, $r);

    $f = path_for($dir, $m['t']);
    $old = load($f);
    $isNew = !$old;
    $oldSize = $isNew ? 0 : (int) @filesize($f);
    $u = usage($dir, $meta);
    if ($isNew && $u['topics'] >= MAX_TOPICS) fail(507, 'full');
    $msg = $old ?: ['t' => $m['t'], 'v' => []];
    $last = $msg['v'] ? end($msg['v'])['u'] : 0;
    $msg['v'][] = ['p' => $p, 'u' => max((int) round(microtime(true) * 1000), $last + 1)];
    $msg['v'] = array_slice($msg['v'], -KEEP);
    $newSize = strlen(GUARD . json_encode($msg));
    if ($u['bytes'] - $oldSize + $newSize > MAX_TOTAL) fail(507, 'full');
    if (!save($f, $msg)) fail(500, 'write');
    $u['bytes'] += $newSize - $oldSize;
    if ($isNew) $u['topics']++;
    save($meta . '/usage.php', $u);
    flock($lock, LOCK_UN);
    echo '{"ok":1}';
    exit;
}

if (isset($_GET['ping'])) { echo '{"ok":1}'; exit; }
$topics = isset($_GET['t']) ? (array) $_GET['t'] : [];
$since = isset($_GET['since']) ? (int) $_GET['since'] : 0;
$pats = [];
foreach ($topics as $t) {
    if (!is_string($t)) continue;
    $base = preg_replace('#/[+\#]$#', '', $t);
    if (preg_match(TOPIC, $base)) $pats[] = $t;
}
if (!$pats || count($pats) > 60) fail(400, 'topic');
$out = [];
$add = function ($m) use (&$out, $since) {
    foreach ($m['v'] as $v) if ($v['u'] > $since) $out[] = ['t' => $m['t'], 'p' => $v['p'], 'u' => $v['u']];
};
$exact = array_filter($pats, function ($t) { return !preg_match('#/[+\#]$#', $t); });
if (count($exact) === count($pats)) {
    foreach ($exact as $t) {
        $f = path_for($dir, $t);
        if (is_file($f) && filemtime($f) * 1000 >= $since - 2000) { $m = load($f); if ($m && isset($m['v'])) $add($m); }
    }
} else {
    foreach (glob($dir . '/*.php') as $f) {
        if ($since && filemtime($f) * 1000 < $since - 2000) continue;
        $m = load($f);
        if (!$m || !isset($m['t'], $m['v'])) continue;
        foreach ($pats as $pt) if (matches($pt, $m['t'])) { $add($m); break; }
    }
}
echo json_encode($out);
