<?php
// 设置 HTTP 头信息，禁止浏览器缓存页面
header('Cache-Control: no-cache, no-store, must-revalidate');
header('Pragma: no-cache');
header('Expires: 0');
?>
<html>
<head>
<meta charset="UTF-8">
<title>论坛</title>
<script>
// 禁用右键菜单
document.addEventListener('contextmenu', function(e) {
    e.preventDefault();
});
// 禁用查看源代码的快捷键（部分浏览器有效）
document.addEventListener('keydown', function(e) {
    if (e.ctrlKey && (e.key === 'u' || e.key === 'U')) {
        e.preventDefault();
    }
    // 禁止使用 F12 打开开发者工具
    if (e.key === 'F12') {
        e.preventDefault();
    }
    // 新增：禁用 Ctrl + Shift + I 打开开发者工具
    if (e.ctrlKey && e.shiftKey && (e.key === 'i' || e.key === 'I')) {
        e.preventDefault();
    }
});
// 检测开发者工具是否打开
let devtoolsOpen = false;
function detectDevTools() {
    const threshold = 160;
    const widthThreshold = window.outerWidth - window.innerWidth > threshold;
    const heightThreshold = window.outerHeight - window.innerHeight > threshold;
    if (widthThreshold || heightThreshold) {
        if (!devtoolsOpen) {
            // 当检测到开发者工具打开时，刷新页面
            window.location.reload();
            devtoolsOpen = true;
        }
    } else {
        devtoolsOpen = false;
    }
}
// 定期检测开发者工具是否打开
setInterval(detectDevTools, 500);
window.alert = function(d) {
    let flag = 'flag_TODO';
    confirm(`${d}\n${flag}`);
}
</script>
</head>

<body>
<h1>在论坛里，你能发言，也能看到别人的发言</h1>
<div><small>不要缩放页面</small></div>
<?php
$con = mysqli_connect('localhost', 'root', 'root');
mysqli_select_db($con, 'hzuctf');

// 插入
$comment = $_POST['comment'];
if (isset($comment)) {
    $comment = mysqli_real_escape_string($con, $comment);
    $sql = "insert into posts (comment) values ('$comment')";
    mysqli_query($con, $sql);
}

// 查询
$sql = 'select comment from posts';
$result = mysqli_query($con, $sql);
while (true) {
    if (!$result) {
        break;
    }
    $row = mysqli_fetch_array($result);
    if ($row) {
        echo '<div>'.$row['comment'].'</div>';
    } else {
        break;
    }
}
?>
<form action="index.php" name="login_form" method="post">
  <table>
    <tr>
      <td>评论</td>
      <td>
        <textarea name="comment"></textarea>
      </td>
    </tr>
    <tr>
      <td>
        <input type="submit" value="发表">
      </td>
    </tr>
  </table>
</form>
</body>

</html>
