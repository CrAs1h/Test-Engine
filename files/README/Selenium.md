
### 驱动安装

### 定位方式
```python
from selenium import webdriver
from selenium.webdriver.common.by import By

# 初始化浏览器为谷歌浏览器
chr = webdriver.Chrome()

# 通过 xpath 表达式定位
chr.find_element(By.XPATH, "//*[@id='search']")
# 通过 class 属性值定位
chr.find_element(By.CLASS_NAME, "element_class_name")
# 通过 id 属性值定位
chr.find_element(By.ID, "element_id")
# 通过 name 属性值定位
chr.find_element(By.NAME, "element_name")
# 通过<a>标签内文本定位，即精准定位。
chr.find_element(By.LINK_TEXT, "element_link_text")
# 通过 css 选择器定位
chr.find_element(By.CSS_SELECTOR, "element_css_selector")
#	通过 tag 标签名定位
chr.find_element(By.TAG_NAME, "element_tag_name")
# 通过<a>标签内部分文本定位，即模糊定位。
chr.find_element(By.PARTIAL_LINK_TEXT, "element_partial_link_text")
```