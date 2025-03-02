<?php

$temp_file = $_FILES['upload_file']['tmp_name'];
$img_path = 'upload/' . $_FILES['upload_file']['name'];
if ($_FILES['upload_file']['type'] == 'image/png') {
    if (move_uploaded_file($temp_file, $img_path)){
    echo 'upload success: ' . $img_path;
    } else {
    echo 'upload failed!';
    }
} else {
  echo '只接受image/png类型的文件';
}

echo '<br>';
highlight_file(__FILE__);

?>
