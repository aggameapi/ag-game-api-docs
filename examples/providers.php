<?php
// PHP 8 CLI with HTTP stream support.
$body = in_array('--invalid', $argv, true) ? '{"invalid":true}' : '{}';
$context = stream_context_create(['http' => [
    'method' => 'POST',
    'header' => 'Content-Type: application/json',
    'content' => $body,
    'timeout' => 3,
    'follow_location' => 0,
    'ignore_errors' => true,
]]);
$stream = fopen('http://127.0.0.1:48765/game/v5/providers', 'r', false, $context);
if (!$stream) {
    fwrite(STDERR, "Start the local exercise first.\n");
    exit(1);
}
$status = stream_get_meta_data($stream)['wrapper_data'][0];
$result = json_decode(stream_get_contents($stream), true, 512, JSON_THROW_ON_ERROR);
fclose($stream);
if (!str_contains($status, ' 200 ') || ($result['code'] ?? '') !== 'C10000') {
    fwrite(STDERR, ($result['code'] ?? 'Unexpected response') . "\n");
    exit(1);
}
echo json_encode($result['data'], JSON_THROW_ON_ERROR), "\n";
