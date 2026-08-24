# Build HTML

# URL
#	https://docs.python.org/3/library/xml.etree.elementtree.html

import logging

# Encoding base
import xml.etree.ElementTree as ET
from . import html_base

# Page components
from . import html_title
from . import html_meta
from . import html_stylesheet
from . import html_javascript



class HTMLHeader (html_base.HTMLBase):
	def __init__(self):
		super().__init__("head")
		self.logger				=	logging.getLogger("HTMLHeader")

	def __del__(self):
		super().__del__()

	# Header Specific Builders
	## TITLE
	def title(self, title):
		hTitle = html_title.HTMLTitle(title)
		self.addHTMLtoElement(hTitle.get())
		return hTitle


	## META
	def meta(self, key, value):
		hMeta = html_meta.HTMLMeta(title)
		self.addHTMLtoElement(hMeta.get())
		return hMeta

	## CSS StyleSheet
	def addStyleSheet(self, styleSheet):
		hStyle = html_stylesheet.HTMLStyleSheet(styleSheet)
		self.addHTMLtoElement(hStyle.get())
		return hStyle


	## JAVASCRIPT
	def addJavascript(self, javascript):
		hJavascript = html_javascript.HTMLJavaScript(javascript)
		self.addHTMLtoElement(hJavascript.get())
		return hJavascript
