<?php
$password = 'TODO';
if ($_POST['username'] === 'admin' && $_POST['password'] === $password) {
    system('cat /flag'); // 执行cat命令显示文件/flag的内容
} else {
    echo "用户名或密码错误！";
}
?>
