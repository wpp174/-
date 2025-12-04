import requests
from bs4 import BeautifulSoup
import re
import gzip
from io import BytesIO


def fetch_baidu_data(keyword):
    """
    抓取百度网页搜索的结果
    :param keyword: 搜索关键词
    :return: 搜索结果列表，每个结果包含标题、概要、封面、原始URL和来源
    """
    results = []
    try:
        # 构建百度搜索URL
        url = f"https://www.baidu.com/s?wd={keyword}"
        
        # 设置请求头
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'Accept-Language': 'zh-CN,zh;q=0.9',
            'Accept-Encoding': 'identity',  # 明确不接受压缩
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'Referer': 'https://www.baidu.com/',
        }
        
        # 发送请求
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # 检查请求是否成功
        
        # 自动检测编码
        if response.encoding == 'ISO-8859-1':
            response.encoding = response.apparent_encoding
        
        html_content = response.text
        
        # 保存响应内容到文件，用于调试
        with open('debug_response.html', 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        # 检查获取到的内容
        print(f"获取到的HTML长度: {len(html_content)} 字符")
        print(f"前500个字符: {html_content[:500]}...")
        
        # 解析HTML
        soup = BeautifulSoup(html_content, 'html.parser')
        
        # 直接查找h3标签，百度搜索结果标题通常在h3内
        h3_tags = soup.find_all('h3')
        print(f"找到 {len(h3_tags)} 个h3标签")
        
        # 遍历h3标签，寻找搜索结果
        for i, h3 in enumerate(h3_tags):
            try:
                # 查找h3内的a标签
                a_tag = h3.find('a')
                if a_tag:
                    href = a_tag.get('href', '')
                    title = a_tag.get_text(strip=True)
                    
                    # 如果有链接和标题，可能是搜索结果
                    if href and title and len(title) > 5:
                        # 查找父div，获取更多信息
                        parent_div = h3.find_parent('div')
                        if parent_div:
                            # 提取概要
                            summary = ""
                            # 查找兄弟元素中的文本
                            siblings = parent_div.find_all(['div', 'span'])
                            for sibling in siblings:
                                sibling_text = sibling.get_text(strip=True)
                                if sibling_text and sibling_text != title:
                                    summary = sibling_text
                                    break
                            
                            # 提取来源
                            source = ""
                            # 尝试从链接中提取域名
                            if href.startswith('http'):
                                from urllib.parse import urlparse
                                parsed_url = urlparse(href)
                                source = parsed_url.netloc
                            
                            # 提取封面图片
                            cover = ""
                            img_tag = parent_div.find('img')
                            if img_tag:
                                cover = img_tag.get('src', '')
                                if cover and not cover.startswith('http'):
                                    cover = f"https://www.baidu.com{cover}"
                            
                            # 添加到结果列表
                            results.append({
                                '标题': title,
                                '概要': summary,
                                '封面': cover,
                                '原始URL': href,
                                '来源': source
                            })
                            
                            print(f"找到搜索结果 {i}: 标题='{title[:30]}...', 来源='{source}', URL='{href[:50]}...'")
            except Exception as e:
                print(f"处理h3 {i} 时出错: {e}")
                continue
        
        # 过滤掉重复的结果
        seen_urls = set()
        unique_results = []
        for result in results:
            if result['原始URL'] not in seen_urls:
                seen_urls.add(result['原始URL'])
                unique_results.append(result)
        
        results = unique_results
        
        return results
        
    except requests.exceptions.RequestException as e:
        print(f"网络请求错误: {e}")
        return results
    except Exception as e:
        print(f"解析错误: {e}")
        return results


if __name__ == "__main__":
    # 测试函数
    keyword = "成都"
    data = fetch_baidu_data(keyword)
    print(f"共抓取到 {len(data)} 条数据")
    for item in data:
        print(f"标题: {item['标题']}")
        print(f"概要: {item['概要']}")
        print(f"封面: {item['封面']}")
        print(f"原始URL: {item['原始URL']}")
        print(f"来源: {item['来源']}")
        print("-" * 50)
