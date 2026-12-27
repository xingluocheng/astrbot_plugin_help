"""astrbot_plugin_help —— 所有指令只在 /help 里维护一份。"""

from __future__ import annotations

from astrbot.api import logger
from astrbot.api.event import AstrMessageEvent, filter
from astrbot.api.star import Context, Star

TAG = "[help]"

HELP_TEXT = """【指令总览】

■ 自拍
/自拍              现在拍一张
/自拍 穿连裤袜       拍的时候带要求，直接写在后面
/自拍状态           冷却、上次发图时间、还能不能发
/自拍帮助           看自拍相关的说明

■ 鱼片（成人图箱）
/鱼片              发最新一张
/鱼片 3            发三张
/鱼片 连裤袜        按文件名找，找不到就随便挑
也可以直接说：「打开鱼片文件夹发几张」「来点鱼片」「上次那张呢」
不加斜杠也会发。

■ 电脑
/电脑 打开记事本     让她在你电脑上做一件事
/电脑 看看CPU温度    查状态、开软件、看进程都能说
做完会截一张图给你看，等屏幕不再动才截，不抢跑。

  ▸ 她能直接干的（说话就行，不用指令）
  切窗口    「把微信切到前面」「看看现在开着什么」
  打字      「把这段粘进去」「帮我填这个框」
  微信      「给落发消息说我晚点到」—— 切微信、Ctrl+F 搜人、进对话、粘贴、回车
  命令      「列一下 D 盘大文件」
  文件      「读一下这个文件」「把这张图发我」

  ▸ 做不到的
  微信里按微信号/备注搜到人靠的是 Ctrl+F 全局搜索，搜不到就是备注名不对，换昵称再试。

■ 空间
/空间 方向          主人或熟人点单，按你说的方向写一条
                    例：/空间 用嫌弃的语气说说主人又熬夜了
/空间发             她自己自由发挥一条
/空间状态           开关、冷却、已发条数、表情包分类
/空间测试           只生成不发，验证文案和配图链路
/空间帮助           空间插件的详细说明

  ▸ 谁能用
  主人（3640280199）和 allow_ids 里的人（现在是落 3640008347）。
  别的人叫不动。断粮、充值的自动判断仍然只认主人。

  ▸ 配图（重点）
  配图只对「/空间 方向」这条生效，自由发帖不画图。

  想让她画：
    /空间 今天心情不错 带图
    /空间 撒个娇 配图
    /空间 说说下雨天 画一张
  文案里出现「带图」「配图」「画一张」就强制画一张，
  写图的内容就是去掉这几个词以后剩下的话。

  想让她别画：
    /空间 就想发句废话 不带图
  出现「不带图」「纯文字」「不要图」就不画。

  什么都不写：看配置 selfie_attach（现在是开），默认画一张。

  ▸ 画的是谁
  联动自拍插件，用她自己的形象和现在的 LoRA 档位画，
  不是随便网上找的图。画失败就退回纯文字，不会卡住。

  ▸ 表情包
  现在表情包目录是空的，配图实际只有自拍这一条路。
  想用表情包就往 plugin_data/astrbot_plugin_qzone_mood 下面建分类目录，
  目录名就是分类：happy / sad / shy / food / teasing / money / affection / reply
  放图进去即可，配置里 meme_enabled 开着就会挑。
  meme_max_images 是上限（现在 2 张），自拍图存在时不再叠表情包。

  ▸ 自动发（不受这些指令影响）
  每 8 条消息她自己读一遍上下文，判断心情/断粮/充值再决定发不发；
  难过到 70 分以上发，断粮、充值只认主人；
  距上次满 12 小时且有新消息会自由发一条；
  自动触发之间至少隔 90 分钟，手动点单不受冷却限制。

  ▸ 问她心情（不用指令）
  「你现在心情怎么样」「开心吗」「刚才为什么难过」直接问，她现场感受一遍再答。

■ 亲密度
/亲密度            看当前亲密度
/好感度            同上

■ 会话
/reset             清空这轮上下文
/help              就是这一页
"""


class HelpPlugin(Star):
    def __init__(self, context: Context, config: dict | None = None):
        super().__init__(context)
        self.config = config or {}
        logger.info(f"{TAG} 已加载，指令总览在 /help")

    async def initialize(self):
        from .siblings import notice_once

        notice_once(self.context)

    @filter.command("help")
    async def cmd_help(self, event: AstrMessageEvent):
        """所有指令都在这儿。"""
        yield event.plain_result(HELP_TEXT)

    @filter.command("帮助")
    async def cmd_help_cn(self, event: AstrMessageEvent):
        """中文别名。"""
        yield event.plain_result(HELP_TEXT)

    @filter.command("指令")
    async def cmd_help_list(self, event: AstrMessageEvent):
        """另一个别名。"""
        yield event.plain_result(HELP_TEXT)
