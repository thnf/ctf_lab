<?php

highlight_file('hint.php');

// $db_name = 'TODO_DB_NAME';
// $table_name = 'TODO_TABLE_NAME';

$con = mysqli_connect('localhost', 'root', 'root');
mysqli_select_db($con, $db_name);

$id = $_GET['id'];
if (!$id) {
    die('?id=1');
}

// 你能绕过吗？
if (preg_match('/union/i', $id)) {
    die('no union');
}
if (preg_match('/and/i', $id)) {
    die('no and');
}

if (strpos($_SERVER['HTTP_USER_AGENT'], 'sqlmap') !== false) {
    die('先学好sql注入的原理，再用sqlmap吧');
}

$id = preg_replace('/\/\*/', '', $id); // 过滤/*
$id = preg_replace('/--/', '', $id); // 过滤--
$id = preg_replace('/#/', '', $id); // 过滤#
$id = preg_replace('/ /', '', $id); // 过滤空格

$sql = "select username, passwd from users where id='$id' limit 0,1";
echo '<div><code>' . $sql . '</code></div>';
$result = mysqli_query($con, $sql);
if ($result) {
    $row = mysqli_fetch_array($result);
    if ($row) {
        echo 'username: ' . $row['username'];
        echo '<br>';
        echo 'password: ' . $row['passwd'];
    } else {
        echo 'no result';
    }
} else {
    print_r(mysqli_error($con));
}

?>