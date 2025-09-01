# CDPTool



> 脚本可能存在些bug，有bug请反馈

## 更新20250901
版本 139.0.7258.155 内存格式变化，需要更改新的启动方式、脚本获取数据方式

- 打开chrome cdp ，并设置可以跨域，同时设置浏览器操作目录
```
Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome --remote-debugging-port=2333 "--remote-allow-origins=*" --user-data-dir="/Users/xrd/tools/cdp/cdptemp"
```
- 脚本已更新

## 思路

核心思路是通过开启chrome的debugger，通过脚本连接chrome的cdp，获取断点处浏览器内存中的数据，进行操作

<img src="README.assets/image-20240126153740023.png" alt="image-20240126153740023" style="zoom:50%;" />

## 用法

### MacOS

- 开启Chrome Protocol Monitor

<img src="README.assets/image-20240126153559736.png" alt="image-20240126153559736" style="zoom:50%;" />

<img src="README.assets/image-20240126153637048.png" alt="image-20240126153637048" style="zoom:50%;" />

- 打开chrome cdp ，并设置可以跨域

```
/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome --remote-debugging-port=2333 "--remote-allow-origins=*"
```

- 找到明文传入位置，下断点，走到断点

<img src="README.assets/image-20240126153856289.png" alt="image-20240126153856289" style="zoom:50%;" />

- 运行脚本，调用js中的函数，获取加解密内容

<img src="README.assets/image-20240126153951261.png" alt="image-20240126153951261" style="zoom:50%;" />



### Windows

- 找到chrome的位置（一般为C:\Program Files\Google\Chrome\Application\chrome.exe），在该目录以**管理员身份**运行终端（示例使用的是powershell），使用如下命令启动chrome cdp

```shell
  .\chrome.exe  --disable-web-security --user-data-dir="C:\MyChromeDevUserData" --remote-debugging-port=2333 --remote-allow-origins=*
```

<img src="README.assets\image-20240429120345875.png" alt="image-20240429120345875.png" style="zoom:50%;" />

- 在弹出的chrome中，开启Chrome Protocol Monitor

 <img src="README.assets\image-20240429120406021.png" alt="image-20240429120406021.png" style="zoom:50%;" />

- 找到明文传入位置，下断点，运行到断点

  <img src="README.assets\image-20240429120632057.png" alt="image-20240429120632057.png" style="zoom:50%;" />

- 运行脚本，即可直接调用前端的加解密函数（如果需要传入json字符串，因powershell对双引号的转义解析问题，请使用cmd，如果cmd中有解析问题请使用powershell）

<img src="README.assets\image-20240429122001088.png" alt="image-20240429122001088.png" style="zoom:50%;" />

