<?php
highlight_file(__FILE__);

$data = unserialize($_POST['data']);
if ($data['username'] === 'admin333' && $data['password'] === '837432894923478') {
    system('cat /flag');
} else {
    echo 'wrong!';
}
?>
