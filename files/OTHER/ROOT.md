# 高版本Android 使用 Magisk ROOT 后抓包

##           * 基础软件包下载

- [Adb SDK Platform-Tools](https://developer.android.google.cn/studio/releases/platform-tools)`安装完毕需配置环境变量`
- [其他用到的工具合集](https://wwi.lanzoup.com/b01jsh7sb)`密码：g1kp`

##           * 解除 bootloader 锁

```text
进入MIUI解锁地址：http://www.miui.com/unlock/index.html
打开手机开发者模式，开启OEM 解锁
安装下载工具 miflash-unlock 之后打开
登录小米账号之后关机，同时按住 【音量减】 和 【电源键】进入 fastboot 模式，连接电脑
点击解锁（如果是新手机得等待七天） 
```

##           * 安装面具 Magisk（Root 权限管理）

1. 下载并安装 [Magisk-APP](https://github.com/topjohnwu/Magisk/releases)

##         * 下载系统ROM镜像

```text
1. 查看系统当前[版本]和[型号]
```

![avatar](../IMAGES/root/devices_info.png)

```text
2. 下载当前系统的镜像[小米官方Rom](https://xiaomirom.com/)
```

![avatar](../IMAGES/root/search_rom.png)
![avatar](../IMAGES/root/chooes_rom.png)
![avatar](../IMAGES/root/chooes_rom_type.png)
![avatar](../IMAGES/root/download_rom.png)

---

##       * 解压反编译 payload.bin

1. 下载适合自己电脑的 [payload_dumper_go](https://github.com/ssut/payload-dumper-go/releases/)
2. 解压文件得到`payload-dumper-go.exe`
3. 将`ROM`中解压得到的`payload.bin`文件放到同一目录下
4. 然后将`payload.bin`拖到`payload-dumper-go.exe`上面（砸上去）
   ![avatar](../IMAGES/root/bin.png)
   ![avatar](../IMAGES/root/rom_unzip.png)
5. 在解压的`extracted`文件夹中拿到`boot.img`文件

---

##       * 修补Boot.img

1. 将Boot.img 移动到手机根目录下
2. 用手机打开Magisk

```
点击Magisk 的安装
```

![avatar](../IMAGES/root/install.png)

```
点击选择并生成修补文件
```

![avatar](../IMAGES/root/choees_file.png)

```text
选择上传到手机跟目录上的【boot.img】文件，通过打印的日志在目录中找到修补完成的文件【magisk_patched-26400_5jZEi.img】
```

![avatar](../IMAGES/root/path.png)

##     * 安装驱动

1. 在 [工具集](https://wwi.lanzoup.com/b01jsh7sb)`密码：g1kp`中下载` 一键安装安卓驱动_V1.0.5.zip`
2. 打开一键安装

## * 安装
1. 断开手机的USB
2. 将手机关机
3. 同时按住 【音量减】 和 【电源键】 进入 fastboot 模式 
4. 连接USB
5. 
##    * 安卓系统证书移动模块 Move Certificates

```text
在 Android 6.0 后，APP 默认只信任系统自带的CA证书，
而我们刚才安装的证书只是用户证书，所以会出现无法抓包或抓包乱码的情况，
但可以使用 Magisk 的模块——Move Certificates解决
原理便是将原本配置在用户目录的证书移动到系统目录证书上面
```

[Magisk-Modules-Repo](https://github.com/Magisk-Modules-Repo/movecert)

1. 下载Github仓库中的源代码ZIP
2. 将代码解压到一个文件夹中
3. 全选项目文件重新压缩成ZIP文件

---
![avatar](../IMAGES/root/github_code.png)
---

4. 安装模块

### 方法 1：使用Magisk安装`tips:如果安装失败请用方法2`

```text
方法1: 将压缩包复制到手机中，打开【magisk】-【模块】-【从本地安装】-【选择压缩包】安装
```

```text
方法2：将压缩包复制到手机中使用以下命令安装
```

```markdown
adb shell
su
magisk --install-module /sdcard/movecert-master.zip
```

---

## 收尾

1. 将手机和电脑连接到同一网络下，配置代理
2. 下载证书到本地
3. 安装证书
4. 打开【信任的凭证】查看证书是否被安装正确（是否被安装到【用户】目录下）
5. 打开`Magisk`确认`Move Certificates`已经打开
6. 重启手机
7. 打开【信任的凭证】查看证书是否被移动到`系统`目录下，且开启
8. 接下来就能正常抓包了，如果无法抓被就是抓包工具、配置问题、网络、防火墙等问题

## 参考教程

- [基础教程 - 学会用自己的右手安装Magisk](https://www.kdocs.cn/l/cmZ9QbhNnrHL)
- [MIUI 13 折腾面具Magisk、Root 保姆级过程分享](https://www.bilibili.com/read/cv16207604/)
