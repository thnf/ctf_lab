<html>
<head>
	<meta charset="UTF-8">
</head>

<body>
<div>登录框绕过你可会？</div>
<div>登录先用这条sql语句试试水</div>
<code>
select * from users where username='xxx' and passwd='xxx' limit 0,1
</code>
<form action="login.php" name="login_form" method="post">
  <table>
    <tr>
      <td>用户名</td>
      <td>
        <input type="text" name="username"/>
      </td>
    </tr>
    <tr>
      <td>密码</td>
      <td>
        <input type="password" name="passwd"/>
      </td>
    </tr>
    <tr>
      <td>
        <input type="submit" value="登录">
      </td>
    </tr>
  </table>
</form>
</body>

</html>
