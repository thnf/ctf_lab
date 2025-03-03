<?php

// $FLAG="TODO";
$dbName = "hzuctf";
$tableName = "users";
$con = mysqli_connect('localhost', 'root', 'root');
mysqli_select_db($con, $dbName);

$username = $_POST['username'];
$passwd = $_POST['passwd'];
$sql = "select * from $tableName where username='$username' and passwd='$passwd' limit 0,1";

echo $sql;
echo '<br>';

$result = mysqli_query($con, $sql);
if ($result) {
    $row = mysqli_fetch_array($result);
    if ($row) {
        echo $FLAG;
    } else {
        echo '用户名或密码错误';
    }
} else {
    echo mysqli_error($con);
}

?>
