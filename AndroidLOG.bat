@echo off
SET adb=adb.exe

set YYYYmmdd=%date:~2,2%%date:~5,2%%date:~8,2%
:: 处理小时可能只有1位的情况（补零）
set "HH=%time:~0,2%"
set "HH=%HH: =0%"
:: 处理分钟可能只有1位的情况
set mm=%time:~3,2%
set thislogdir=%YYYYmmdd%%HH%%mm%

for /F %%i in ('%adb% get-serialno') do ( set serial=%%i)
echo "Device Sn=%serial%,dir=%thislogdir%"

set devdir=%thislogdir%\%serial%
mkdir %devdir%

echo "change root shell"
%adb% root

%adb% pull -a /data/system/uiderrors.txt %devdir%
%adb% pull -a /cache/recovery %devdir%/recovery

echo "Reading tombstone ..."
%adb% pull -a /data/tombstones/ %devdir%
%adb% pull -a /data/user_de/0/com.android.shell/files/bugreports %devdir%
%adb% pull -a /data/misc/apexdata/com.android.wifi/WifiConfigStore.xml %devdir%

echo "getting  prop information..."
%adb% shell getprop > %devdir%\prop.txt

rem 20190812:增加截屏截图显示，主要用于分析开机不能显示主界面的问题=====
%adb% shell mkdir /data/misc/sf/
%adb% shell screencap /data/misc/sf/sc.png

%adb% pull -a /data/misc/sf %devdir%

@echo "pulling logd log"
@@mkdir  .\%devdir%\logd
:: 获取设备上 /data/misc/logd 目录下最新的 50 个文件
for /f "delims=" %%i in ('adb shell "ls -t /data/misc/logd/ | head -n 50"') do (
    echo %%i
    :: 使用 adb pull 命令导出文件
    adb pull -a "/data/misc/logd/%%i" "%devdir%\logd\%%i"
)

set anrdir=/data/anr
echo "pulling  %anrdir%..."
%adb% shell ls -l %anrdir%
%adb% pull -a %anrdir% %devdir%

set wifibtdir=/data/misc/bluedroid
echo "pulling wifi,bt Log ..."
%adb% shell ls -l %wifibtdir%
%adb% pull -a %wifibtdir% %devdir%

@set bluetoothdir=/data/misc/bluetooth
@%adb% shell ls -l %bluetoothdir%
@%adb% pull -a %bluetoothdir% %devdir%

echo "pulling pstore Log ..."
%adb% pull -a /sys/fs/pstore %devdir%

echo "pulling dropbox Log ..."
%adb% shell dumpsys dropbox --file
%adb% pull -a /data/system/dropbox %devdir%

echo "pull bugreport, time is long, please wait a moment...."
@REM %adb% bugreport %devdir%
%adb% shell free > %devdir%/free.txt
%adb% shell "cat /proc/meminfo" > %devdir%/meminfo.txt
%adb% shell "dumpsys meminfo" > %devdir%/dump_meminfo.txt

@rem 读取进程信息，以及sysrq信息,通过 power查看为什么不进入休眠============
@%adb% shell dmesg > %devdir%\kernel.txt
@%adb% shell getprop > %devdir%\prop.txt
@%adb% shell ps -ef > %devdir%\ps.txt
@%adb% shell procrank > %devdir%\procrank.txt
@REM @%adb% shell cat /proc/meminfo > %devdir%\meminfo.txt
@%adb% shell top -n 1 > %devdir%\top.txt
@%adb% shell busybox mpstat -P ALL 1 1 > %devdir%\mpstat.txt

@%adb% shell dumpsys power > %devdir%\power.txt
@echo "====================================" >> %devdir%\power.txt
@echo "kernel wake lock:" >> %devdir%\power.txt
@%adb% shell cat /sys/power/wake_lock >> %devdir%\power.txt

@rem 读取CPU/DDR频率信息===============
@echo "getting  CPU/DDR freqs to freq.txt..."
@echo  "DEVICE SN: %serial%" > %devdir%\freq.txt
@echo "MAX CPU FREQ:" >> %devdir%\freq.txt
@%adb% shell cat /sys/devices/system/cpu/cpufreq/policy0/scaling_max_freq >> %devdir%\freq.txt
@echo "CUR CPU FREQ:" >> %devdir%\freq.txt
@%adb% shell cat /sys/devices/system/cpu/cpufreq/policy0/scaling_cur_freq >> %devdir%\freq.txt
@echo "CUR DDR FREQ:" >> %devdir%\freq.txt
@%adb% shell cat /sys/class/devfreq/dmc/cur_freq >> %devdir%\freq.txt
@echo "system_status:" >> %devdir%\freq.txt
@%adb% shell cat /sys/class/devfreq/dmc/system_status >> %devdir%\freq.txt

@set update_engine_dir=/data/misc/update_engine
@%adb% shell ls -l %update_engine_dir%
@%adb% pull -a %update_engine_dir% %devdir%

@set update_engine_log_dir=/data/misc/update_engine_log
@%adb% shell ls -l %update_engine_log_dir%
@%adb% pull -a %update_engine_log_dir% %devdir%

@echo "Reading Android Log ..."
@%adb% logcat -b all -d > %devdir%/android.txt

echo "---------------------over--------------------------"

