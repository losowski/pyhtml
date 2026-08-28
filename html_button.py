# Build HTML

# URL
#	https://docs.python.org/3/library/xml.etree.elementtree.html

import logging

# Encoding base
import xml.etree.ElementTree as ET
from . import html_base


class HTMLButton (html_base.HTMLBase):
	def __init__(self, className, textToAdd):
		super().__init__("button")
		self.logger			=	logging.getLogger("HTMLButton")
		self.setClass(className)
		self.setValue(textToAdd)

	def __del__(self):
		super().__del__()


	def noSubmit(self):
		self.setAttrib("type", "button")
	

	def setOnClick(self, functionName):
		name = "{name}()".format(name = functionName)
		self.setAttrib("onclick", name)
