<?php
echo "<h1>你知道http协议吗？</h1>";
echo "<h2>你知道怎么修改请求包吗？</h2>";
echo "<!-- 或许你需要使用工具 -->";
$flag = 'FLAG_TODO';
if ($_SERVER['HTTP_USER_AGENT'] != 'x1cBrowser') {
    die('请使用x1cBrowser浏览器访问');
}
if (!isset($_GET['hello'])) {
    die('<br>请用GET方式传递hello=world');
}
if ($_GET['hello'] != 'world') {
    die('<br>hello参数值不正确');
}
if (!isset($_POST['web'])) {
    die('<br>请用POST方式传递web=security');
}
if ($_POST['web'] != 'security') {
    die('<br>web参数值不正确');
}
if (!isset($_COOKIE['flag'])) {
    die('<br>请设置cookie flag=secret');
}
if ($_COOKIE['flag'] != 'secret') {
    die('<br>cookie flag值不正确');
}
if ($_SERVER['HTTP_REFERER'] != 'http://localhost:8080/') {
    die('<br>请从http://localhost:8080/访问');
}
if ($_SERVER['HTTP_X_FORWARDED_FOR'] != '127.0.0.1') {
    die('<br>请从127.0.0.1访问');
}
echo $flag;
echo "<br>";
echo '<h1>看来你知道http协议了</h1>';