<html>
<head>
	<meta charset="UTF-8">
</head>

<body>
<table>
<tr>
    <td>用户名</td>
    <td>
    <input type="text" name="username" id="username"/>
    </td>
</tr>
<tr>
    <td>密码</td>
    <td>
    <input type="password" name="password" id="password"/>
    </td>
</tr>
<tr>
    <td>
    <input type="submit" value="登录" onclick="javascript:doLogin()">
    </td>
</tr>
</table>
<div id="msg">🕵️‍♂️ 端口狩猎：7000-7999间隐藏的服务等待被发现，XXE是你的猎枪</div>
</body>

<script type='text/javascript'>
function doLogin(){
    var username = document.getElementById("username").value;
    var password = document.getElementById("password").value;
    if(username == "" || password == ""){
        alert("请输入用户名和密码");
        return;
    }

    var data = "<user><username>" + username + "</username><password>" + password + "</password></user>";
    fetch("login.php", {
        method: "POST",
        headers: {
            "Content-Type": "application/xml;charset=utf-8"
        },
        body: data
    })
    .then(response => response.text())
    .then(str => (new window.DOMParser()).parseFromString(str, "text/xml"))
    .then(result => {
        var code = result.getElementsByTagName("code")[0].childNodes[0].nodeValue;
        var msg = result.getElementsByTagName("msg")[0].childNodes[0].nodeValue;
        if(code == "0"){
            document.getElementById("msg").textContent = msg + " 登陆失败!";
        }else if(code == "1"){
            document.getElementById("msg").textContent = msg + " 登陆成功!";
        }else{
            document.getElementById("msg").textContent = "error:" + msg;
        }
    })
    .catch(error => {
        document.getElementById("msg").textContent = error;
    });
}
</script>

</html>
