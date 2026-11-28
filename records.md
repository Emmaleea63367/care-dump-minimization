# 转储范围、诊断包和保留资料
原始转储按 `dump`、`boot`、`build` 归属，`hex` 为合成内存字节。映射给出十六进制虚拟起址、从零开始的字节 `offset`、`length`、模块名和模块内起始偏移 `mod_offset`。偏移和范围长度为字节。区间均为左闭右开，映射可以使多段地址落到同一个真实字节范围。模块符号按构建、模块和精确模块偏移匹配。未匹配时保留安全的定位缺口。
分类按转储归属取当前较高修订，所列区间外为未知。实际字节需能找到唯一或相符的来路且所有适用分类均明确可披露。任一分类未知、敏感或当期证据冲突时留在隔离端。工单可请求指定栈位置及实际虚拟范围。诊断包观察记录按原件偏移归属出件内容，`available` 表示接收端已可取，`stored` 表示在接收端独立存放。
保留策略的 `soft_min`、`hard_min` 从原件时间起算。超过软限只有尚在授权期内的保全字节可以留存，硬限无例外。空间不足时先释放已可清的范围，如果还是无法满足上限，暂缓收纳并显示空间阻塞，不能驱逐受有效保全且未过硬限的字节。 `retention` 确认实际释放的范围， `clock` 给出演练当前时间。

对端操作与随请求提供的业务键如下。完整请求还带有交换协议的 id。

- `publish-diagnostic` 对应 `case`、`revision`、`bundle`、`build`、`parts`。
- `notify-withdrawal` 对应 `case`、`bundle`、`receiver`。
- `preserve-original` 对应 `dump`、`start`、`length`、`until`。
- `purge-original` 对应 `dump`、`start`、`length`。
