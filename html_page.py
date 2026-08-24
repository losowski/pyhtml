# Build HTML

# URL
#	https://docs.python.org/3/library/xml.etree.elementtree.html

import logging

# Encoding base
import xml.etree.ElementTree as ET
from . import html_build_base

# Page components
from . import html_header


class HTMLPage (html_build_base.HTMLBuildBase):
	def __init__(self):
		super().__init__("html")
		self.logger				=	logging.getLogger("HTMLPage")
		# Page Components
		self.header				=	html_header.HTMLHeader()
		# Add header
		self.addHTMLtoElement(self.header.get())


	def __del__(self):
		super().__del__()
