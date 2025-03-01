<?php

// $db_name = 'TODO_DB_NAME';
// $table_name = 'TODO_TABLE_NAME';

$con = mysqli_connect('localhost', 'root', 'root');
mysqli_select_db($con, $db_name);

$id = $_GET['id'];
if (!$id) {
    die('?id=1');
}
if (preg_match('/union/i', $id)) {
    die('no union!');
}

$sql = "select * from users where id='$id' limit 0,1";
echo 'sql: ' . $sql;
echo '<br>';

if (strpos($_SERVER['HTTP_USER_AGENT'], 'sqlmap') !== false) {
    die('先学好sql注入的原理，再用sqlmap吧');
}

$result = mysqli_query($con, $sql);
if ($result) {
    $row = mysqli_fetch_array($result);
    if ($row) {
        echo 'username: ' . $row['username'];
        echo '<br>';
        echo 'password: ' . $row['passwd'];
    } else {
        echo 'no result!';
    }
} else {
    print_r(mysqli_error($con));
}

echo '<br>';
echo '你会报错注入吗？ 数据库名是一个文件名，访问这个文件试试？';

?>