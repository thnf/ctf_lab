<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>一起来学PHP！</title>
</head>
<body>
    <div>
        新建并编辑文件test.php(使用<a href="/.atheos/" target="_blank">在线编辑器</a>，登录用户名和密码都是admin)，然后访问它:
        <a href="/test.php" target="_blank">test.php</a>
    </div>
    <div>
        <?php echo nl2br(file_get_contents('.hint.txt')); ?>
    </div>
</body>
</html>
