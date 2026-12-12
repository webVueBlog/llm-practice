# 从 README 判断项目是否适用

你想在 Python 中把多条 Redis 命令集中发送。搜索时，先把语言、服务名和关键能力写在一起。

## 先预测

一个项目名称里有 Redis，能证明它支持你需要的批量发送吗？

::: details 找证据的位置
项目名只提供线索。要看 README 中有没有符合你需求的用法，并核对默认行为。
:::

## 跟着读一个真实项目

1. 在 GitHub 搜索 [redis python pipeline](https://github.com/search?q=redis+python+pipeline&type=repositories)，也可以直接打开 [redis-py](https://github.com/redis/redis-py)。
2. 在 README 搜索 **Pipelines**，找到创建管道和执行命令的示例。
3. 查找 **transaction**，看默认是否把命令放进事务。事务关系到一组命令怎样一起执行，和减少等待是两个问题。

~~~text
请只阅读 https://github.com/redis/redis-py 的 README。
我想用 Python 集中发送多条命令。请列出相关章节、关键方法和默认事务行为。
每项都给出可回查的位置。没找到的写待确认。不要安装、执行或连接数据库。
~~~

## 核对 AI 的结论

::: details 核对普通 Redis 客户端的示例
找到 pipeline() 和 execute()。前者用于准备一批命令，后者执行并取回结果。普通客户端的管道默认使用事务，可以通过 transaction=False 关闭。不能由此推断所有客户端和集群模式都相同。
:::

至此，你只验证了文档里描述的能力。运行环境是否兼容、实际速度是否满足需求，还需要另行验证。

## 换一道题

你要找一个能离线处理 CSV 的工具。README 里哪些文字能帮助你判断数据是否会上传？
