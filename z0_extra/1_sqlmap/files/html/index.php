<?php

// $db_name = 'TODO_DB_NAME';
// $random_columns = 'TODO_RANDOM_COLUMNS'

$con = mysqli_connect('localhost', 'root', 'root');
mysqli_select_db($con, $db_name);

$id = $_GET['id'];
if (!$id) {
    die('?id=1<br>传入id参数来查询对应id的用户信息吧');
}

// 检查ua必须包含sqlmap
$ua = $_SERVER['HTTP_USER_AGENT'];
if (stripos($ua, 'sqlmap') === false) {
    die('好的，如果你已经学会了sql注入的原理，现在请使用sqlmap工具进行自动化地注入吧');
}

$sql = "select id, username, passwd$random_columns from users where id='$id' limit 0,1";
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
echo '数据库中有个特殊的表，flag就在这个表的数据中<br>';
