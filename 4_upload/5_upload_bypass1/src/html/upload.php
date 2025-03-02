<?php

$temp_file = $_FILES['upload_file']['tmp_name'];
$img_path = 'upload/' . $_FILES['upload_file']['name'];
if (move_uploaded_file($temp_file, $img_path)){
  echo 'upload success: ' . $img_path;
} else {
  echo 'upload failed!';
}

?>
