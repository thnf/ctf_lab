<?php

// $db_name = 'TODO_DB_NAME';
// $table_name = 'TODO_TABLE_NAME';

$con = mysqli_connect('localhost', 'root', 'root');
mysqli_select_db($con, $db_name);

$id = $_GET['id'];
if (!isset($id)) {
    die('?id=1');
}
# 检查id中是否其他sql注入相关的关键词，如sleep，benchmark，if，case等
if (preg_match('/sleep|benchmark|if|case|updatexml|extractvalue|convert|master|truncate|char|declare/i', $id)) {
    die('error');
}
if (preg_match('/ /', $id)) {
    die('不能用空格');
}
$sql = "select * from users where id='$id' limit 0,1";
$result = mysqli_query($con, $sql);
if (!$result) {
    die('error');
}
$row = mysqli_fetch_array($result);
if ($row) {
    echo 'yes';
} else {
    echo 'no';
}


# 在页面不显眼的地方显示当前时间（很小的字体）
echo '<br>';
echo '<div style="font-size:1px;">' . date('Y-m-d H:i:s') . '</div>';