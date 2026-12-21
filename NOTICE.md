# 来源与署名

main.cpp和CMakeLists.txt从作者本人保存的历史课程项目提取。此公开快照不导入旧Git提交、IDE配置或机器路径；代码公开不代表额外授予未声明的项目许可证。

MahjongGB为国标麻将算番接口适配，原目录README保留其上游使用说明与链接：
https://github.com/ailab-pku/Chinese-Standard-Mahjong/tree/master/fan-calculator-usage/Mahjong-GB-CPP

ChineseOfficialMahjongHelper/Classes/mahjong-algorithm来自Jeff Wang维护的国标麻将算法实现，原MIT许可证、作者署名、文档与变更记录保留在该目录。算番、向听数和底层牌型算法属于该第三方库，不能作为本项目作者独立实现的内容。

本项目在提取后调整了 fan_calculator.cpp 中候选番表的生命周期，确保复制最佳结果时对应的番表仍有效。SOURCE-MANIFEST.json 保留提取时的原始校验值。
