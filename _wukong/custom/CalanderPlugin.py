# -*- coding: utf-8-*-

import os
import datetime
import math
from robot import constants, utils
from robot.sdk.AbstractPlugin import AbstractPlugin

class Plugin(AbstractPlugin):

    SLUG = "calander"

    def handle(self, text, parsed):
        # 获取当前时间
        now = datetime.datetime.now()

        # 格式化时间字符串
        formatted_time = now.strftime("%Y年%m月%d日")
        hour = now.hour
        minute = now.minute
        if hour < 5:
            formatted_time += "凌晨"
        elif hour < 10:
            formatted_time += "上午"
        elif hour < 13:
            formatted_time += "中午"
        elif hour < 19:
            formatted_time += "下午"
        else:
            formatted_time += "晚上"
        
        if hour <= 12:
            formatted_time += f"{hour}"
        else:
            formatted_time += f"{math.floor(hour - 12)}"
        
        formatted_time += f"点{minute}分"


        self.say(formatted_time, cache=True)

    def isValid(self, text, parsed):
        return any(word in text.lower() for word in ["几点啦", u"几点了", u"现在时间"])