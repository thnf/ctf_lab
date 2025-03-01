<?php

// $db_name = 'TODO_DB_NAME';

$con = mysqli_connect('localhost', 'root', 'root');
mysqli_select_db($con, $db_name);

$id = $_GET['id'];
if (!$id) {
    die('?id=1<br>尝试获取某个id对应用户的信息吧');
}

if (strpos($_SERVER['HTTP_USER_AGENT'], 'sqlmap') !== false) {
    die('先学好sql注入的原理，再用sqlmap吧');
}

$sql = "select * from users where id='$id' limit 0,1";
$result = mysqli_query($con, $sql);
if ($result) {
    $row = mysqli_fetch_array($result);
    if ($row) {
        echo 'username: ' . $row['username'];
        echo '<br>';
        echo 'password: ' . $row['passwd'];
    } else {
        echo '无结果';
    }
} else {
    print_r(mysqli_error($con));
}

echo '<br>';
echo "网址用的sql语句: $sql";
echo '<br>';
echo '网站根目录下有个以数据库名命名的文件，flag就在这个文件里面';
?>
