<html>
<head>
<meta charset="UTF-8">
</head>

<body>
<?php
include "db.php";

$id = addslashes($_GET['id']);

$result = query("select content from treehole where id='$id';");
echo $result[0]['content'];
?>
</body>
</html>
