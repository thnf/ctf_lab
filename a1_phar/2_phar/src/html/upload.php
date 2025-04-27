<?php

// 移除字符串末尾的点
function deldot($s) {
    for($i = strlen($s) - 1; $i > 0; $i--) {
        $c = substr($s, $i, 1);
        if($i == strlen($s) - 1 && $c != '.') {
            return $s;
        }

        if($c != '.') {
            return substr($s, 0, $i + 1);
        }
    }
}

function isImage($filename){
    $types = '.jpeg|.png|.gif';
    if(file_exists($filename)){
        $info = getimagesize($filename);
        $ext = image_type_to_extension($info[2]);
        if(stripos($types,$ext)>=0){
            return $ext;
        }else{
            return false;
        }
    }else{
        return false;
    }
}

// 允许的文件扩展名
$allow_ext = array(".jpeg", ".png", ".gif");
// 获取上传文件的原始名称
$file_name = trim($_FILES['upload_file']['name']);
// 移除文件名末尾的点
$file_name = deldot($file_name);
// 获取文件扩展名
$file_ext = strrchr($file_name, '.');
// 将文件扩展名转换为小写
$file_ext = strtolower($file_ext); 
// 移除文件扩展名中的 '::$DATA' 字符串
$file_ext = str_ireplace('::$DATA', '', $file_ext);
// 去除文件扩展名前后的空白字符
$file_ext = trim($file_ext); 

if (in_array($file_ext, $allow_ext)) {
    // 获取上传文件的临时路径
    $temp_file = $_FILES['upload_file']['tmp_name'];
    if (isImage($temp_file)) {
        // 定义上传文件的目标路径
        $img_path = 'upload/'.$file_name;
        if (move_uploaded_file($temp_file, $img_path)) {
            echo '上传成功: ' . $img_path;
        } else {
            echo '上传出错！';
        }
    } else {
        echo '你确定真的是图片吗？';
    }
} else {
    echo '只允许上传图片';
}
echo '<br><a href="/">回到首页</a>';
?>
