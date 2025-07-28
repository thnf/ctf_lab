<?php
/**
 * Created by PhpStorm.
 * User: jinzhao
 * Date: 2019/6/21
 * Time: 10:20 PM
 */

include "db.php";

$content = addslashes($_POST['comment']);
$uuid = gen_uuid();

$result = query("insert into treehole(id,content) values ('$uuid','$content');");
echo '/backend/treehole_view.php?id=' . $uuid;
