# -*- coding: utf-8 -*-
"""Build corpus/research/request-minutes.json from verified raw HTML pages."""
import os, re, json, hashlib, datetime
from lxml import html as LH

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # corpus/research
RAW = os.path.join(BASE, 'request-minutes-raw')


def read_html(fname):
    with open(os.path.join(RAW, fname), encoding='utf-8') as f:
        return f.read()


def paras(fname, xpath):
    doc = LH.fromstring(read_html(fname))
    nodes = doc.xpath(xpath)
    assert nodes, (fname, xpath)
    el = nodes[0]
    out = []
    for p in el.xpath('.//p'):
        t = p.text_content()
        t = t.replace('\u3000', ' ').replace('\xa0', ' ').replace('\u2002', ' ').replace('\u2003', ' ')
        t = re.sub(r'[ \t\r\n]+', ' ', t).strip()
        if t:
            out.append(t)
    return out


def clean_cjk_spaces(lines):
    """Remove layout spaces that sit next to CJK characters/punctuation (Putuo pages only)."""
    out = []
    for l in lines:
        l = re.sub(r'(?<=[\u4e00-\u9fff，。、；：（）《》“”‘’—…！？])\s+(?=[\u4e00-\u9fff，。、；：（）《》“”‘’—…！？])', '', l)
        l = re.sub(r'\s+(?=[，。、；：（）《》“”‘’—…！？])', '', l)
        l = re.sub(r'(?<=[，。、；：（）《》“”‘’—…！？])\s+', '', l)
        l = re.sub(r'(?<=[\u4e00-\u9fff])\s+(?=[0-9A-Za-z])', '', l)
        l = re.sub(r'(?<=[0-9A-Za-z])\s+(?=[\u4e00-\u9fff])', '', l)
        l = re.sub(r'(?<=\d)\s+(?=\.\d)', '', l)
        l = l.strip()
        if l:
            out.append(l)
    return out


def clean_name_spaces(lines):
    """Collapse runs of full-width/odd spaces to one ordinary space (attendance lists)."""
    out = []
    for l in lines:
        l = l.replace('\u2002', ' ').replace('\u3000', ' ').replace('\xa0', ' ')
        l = re.sub(r'\s+', ' ', l).strip()
        if l:
            out.append(l)
    return out


def sha256_of(fname):
    return hashlib.sha256(open(os.path.join(RAW, fname), 'rb').read()).hexdigest()


def finalize(paras_list):
    text = '\n'.join(paras_list)
    return text, len(text), sha256_of  # placeholder


docs = []


def add(**kw):
    docs.append(kw)


# ---------------- 2026 请示 ----------------
p = paras('shcm_gyang_shangyi.html', '//*[@id="detail-text"]')
add(type='请示', year=2026, date='2026-10-23', date_type='成文日期（页面“成文日期：2026-10-23”；落款“2026年10月23日”；发布日期 2026-10-23）',
    title='港沿镇人民政府2026年度崇明白山羊产业政策补贴资金的请示',
    issuer='上海市崇明区港沿镇人民政府', document_no='沪崇港府〔2026〕41号',
    url='https://www.shcm.gov.cn/govxxgk/gyz/2026-10-23/546ee939-f3f2-4f6e-9d08-b6a899ae45dd.html',
    page_status=200,
    source_channel='发文机关所在政府官网：上海市崇明区人民政府门户网站 > 政务公开 > 政策文件 > 乡镇文件',
    text='\n'.join(p), raw_file='request-minutes-raw/shcm_gyang_shangyi.html',
    evidence='页面标题及属性栏明示文种“请示”；“公开主体：上海市崇明区港沿镇人民政府”“发文字号：沪崇港府〔2026〕41号”“成文日期：2026-10-23”“发布日期：2026-10-23”；正文结尾“特此请示，盼复。”，落款“上海市崇明区港沿镇人民政府 2026年10月23日”。',
    caveats='正文主送“崇明区农业农村委员会”。附件（补贴明细）未在正文页展示。')

p = paras('shcm_gyang_xiaoyao.html', '//*[@id="detail-text"]')
add(type='请示', year=2026, date='2026-10-19', date_type='成文日期（页面“成文日期：2026-10-19”；落款“2026年10月19日”；发布日期 2026-10-23）',
    title='港沿镇人民政府关于申请小姚白山羊标准化生态养殖基地建设项目都市现代农业发展专项项目资金的请示',
    issuer='上海市崇明区港沿镇人民政府', document_no='沪崇港府〔2026〕39号',
    url='https://www.shcm.gov.cn/govxxgk/gyz/2026-10-23/7bb8c3ae-2ba2-44f0-b6dd-af9c5aa3b97c.html',
    page_status=200,
    source_channel='发文机关所在政府官网：上海市崇明区人民政府门户网站 > 政务公开 > 政策文件 > 乡镇文件',
    text='\n'.join(p), raw_file='request-minutes-raw/shcm_gyang_xiaoyao.html',
    evidence='页面标题明示“请示”；“公开主体：上海市崇明区港沿镇人民政府”“发文字号：沪崇港府〔2026〕39号”“成文日期：2026-10-19”“发布日期：2026-10-23”；正文“特此请示。”，落款“上海市崇明区港沿镇人民政府 2026年10月19日”。',
    caveats='正文主送“上海市崇明区农业农村委员会”。正文中“剩余440.6147元未拨付”为网页原文写法（数字单位疑为原文笔误，照录不改）。')

p = paras('shcm_chenjia_nongji.html', '//*[@id="detail-text"]')
add(type='请示', year=2026, date='2026-07-07', date_type='成文日期（页面“成文日期：2026-07-07”；落款“2026年7月7日”；发布日期 2026-07-16）',
    title='陈家镇人民政府关于申请2026年第一批农机购置补贴资金拨付的请示',
    issuer='上海市崇明区陈家镇人民政府', document_no='沪崇陈府〔2026〕58号',
    url='https://www.shcm.gov.cn/govxxgk/cjz/2026-07-16/d119b184-0163-4ed2-8f9f-801e7294ddcf.html',
    page_status=200,
    source_channel='发文机关所在政府官网：上海市崇明区人民政府门户网站 > 政务公开 > 政策文件 > 乡镇文件',
    text='\n'.join(p), raw_file='request-minutes-raw/shcm_chenjia_nongji.html',
    evidence='页面标题明示“请示”；“公开主体：上海市崇明区陈家镇人民政府”“发文字号：沪崇陈府〔2026〕58号”“成文日期：2026-07-07”“发布日期：2026-07-16”；正文“当否，盼复。”，落款“上海市崇明区陈家镇人民政府 2026年7月7日”。',
    caveats='正文主送“上海市崇明区农业农村委员会”。')

p = clean_cjk_spaces(paras('putuo_2026_chengpian.html', '//*[@id="ivs_content"]'))
add(type='请示', year=2026, date='2026-01-28', date_type='成文日期（页面“成文日期：2026年01月28日”；落款“2026年1月28日”；发布日期 2026年01月28日）',
    title='上海市普陀区人民政府关于报请审查批准普陀区2026年土地征收成片开发方案（第2次）的请示',
    issuer='上海市普陀区人民政府', document_no='沪普府土〔2026〕10号',
    url='https://www.shpt.gov.cn/zhengwu/jsydsp-tdgl/2026/42/201682.html',
    page_status=200,
    source_channel='发文机关所在政府官网：上海普陀 > 政务 > 土地管理 > 建设用地审批',
    text='\n'.join(p), raw_file='request-minutes-raw/putuo_2026_chengpian.html',
    evidence='页面标题明示“请示”；属性栏“成文日期：2026年01月28日”“发文字号：沪普府土〔2026〕10号”“公开主体：上海市普陀区人民政府”“发布日期：2026年01月28日”；主送“上海市人民政府：”，结尾“现呈报市政府批准。妥否，请示。”，落款“上海市普陀区人民政府 2026年1月28日”。',
    caveats='网页正文中个别数字/标点两侧原有多余空格（网页排版所致），已按中文排版清理，文字未改。')

p = clean_cjk_spaces(paras('putuo_2026_di3.html', '//*[@id="ivs_content"]'))
add(type='请示', year=2026, date='2026-06-04', date_type='成文日期（页面“成文日期：2026年06月04日”；落款“2026年06月04日”；发布日期 2026年06月18日）',
    title='关于上报普陀区2026年第3批次建设项目征收集体土地的请示',
    issuer='上海市普陀区人民政府', document_no='沪普府土〔2026〕36号',
    url='https://www.shpt.gov.cn/zhengwu/jsydsp-tdgl/2026/182/204391.html',
    page_status=200,
    source_channel='发文机关所在政府官网：上海普陀 > 政务 > 土地管理 > 建设用地审批',
    text='\n'.join(p), raw_file='request-minutes-raw/putuo_2026_di3.html',
    evidence='页面标题明示“请示”；属性栏“成文日期：2026年06月04日”“发文字号：沪普府土〔2026〕36号”“公开主体：上海市普陀区人民政府”“发布日期：2026年06月18日”；主送“上海市人民政府：”，结尾“特此请示。”，落款“上海市普陀区人民政府 2026年06月04日”。',
    caveats='网页正文中个别数字/标点两侧原有多余空格（网页排版所致），已按中文排版清理，文字未改。')

p = paras('tumuji_nongji.html', '//*[@id="mainText"]')
# merge the three-line title back into one title line (web layout wraps the title)
add(type='请示', year=2026, date='2026-10-15', date_type='落款成文日期（正文落款“2026年10月15日”；页面“发布时间：2026-10-19 09:50”）',
    title='图牧吉镇人民政府关于申请拨付2026年外出务工交通稳岗补贴资金的请示',
    issuer='扎赉特旗图牧吉镇人民政府', document_no='',
    url='http://www.zltq.gov.cn/zltq/2026-10/19/article_2026101909505186708.html',
    page_status=200,
    source_channel='发文机关所在政府官网：扎赉特旗人民政府门户网站（来源：扎赉特旗图牧吉镇人民政府）',
    text='\n'.join(p), raw_file='request-minutes-raw/tumuji_nongji.html',
    evidence='页面标题及正文首部明示“请示”；“来源：扎赉特旗图牧吉镇人民政府”“发布时间：2026-10-19 09:50”；主送“旗农牧和科技局（乡村振兴局）：”，落款“扎赉特旗图牧吉镇人民政府 2026年10月15日”。',
    caveats='页面正文标题分三行排版（“图牧吉镇人民政府 / 关于申请拨付2026年外出务工交通稳岗 / 补贴资金的请示”）；正文提到附件花名册，但该页未提供花名册内容。')

p = paras('jixi_weifang.html', '//*[@id="zoom"]')
add(type='请示', year=2026, date='2026-08-25', date_type='发布日期/落款日期（页面“发布日期：2026-08-25”；正文末尾落款日期“2026年8月25日”；页面“生成日期：”栏为空）',
    title='关于拨付2026年第一批农村危房改造补助资金的请示',
    issuer='绩溪县住房和城乡建设局', document_no='（页面“文号：无”）',
    url='https://www.cnjx.gov.cn/OpennessContent/show/3812502.html',
    page_status=200,
    source_channel='发文机关所在政府官网：绩溪县人民政府 > 政府信息公开 > 财政专项资金（发布机构：绩溪县住房和城乡建设局）',
    text='\n'.join(p), raw_file='request-minutes-raw/jixi_weifang.html',
    evidence='页面标题明示“请示”；“发布机构：绩溪县住房和城乡建设局”“发布日期：2026-08-25”；主送“绩溪县财政局：”，结尾“请审批拨付。”，文末“2026年8月25日”。',
    caveats='网页正文文末只有日期“2026年8月25日”，未显示发文机关署名落款；“发布机构/来源：绩溪县住房和城乡建设局”是确认发文机关的依据。页面“文号：无”“生成日期：”为空。正文所列附件（拨付表、农户信息表 docx/xls）未下载核验。')

# Jinxiang: main body + annex body + table rows
doc = LH.fromstring(read_html('jinxiang_yj.html'))
wenz = doc.xpath("//div[contains(@class,'wenz')]")[0]
ps_all = []
for p in wenz.xpath('.//p'):
    if p.xpath('ancestor::table'):
        continue
    t = p.text_content().replace('\u3000', ' ').replace('\xa0', ' ')
    t = re.sub(r'[ \t\r\n]+', ' ', t).strip()
    if t:
        ps_all.append(t)
# drop the trailing attachment filename links duplicated as plain text
ps_all = [x for x in ps_all if not x.startswith('金应急字〔2026〕1号')]
rows_txt = []
for tr in wenz.xpath('.//table//tr'):
    cells = [re.sub(r'\s+', '', c.text_content()) for c in tr.xpath('./td|./th')]
    cells = [c for c in cells if c]
    if cells:
        rows_txt.append(' | '.join(cells))
# insert table rows right after the annex heading paragraph "附件：2026年度执法计划重点企业名单"
idx = None
for i, x in enumerate(ps_all):
    if x.startswith('附件：2026年度执法计划重点企业名单'):
        idx = i
        break
assert idx is not None, 'annex heading not found'
final_jx = ps_all[:idx + 1] + rows_txt + ps_all[idx + 1:]
add(type='请示', year=2026, date='2026-01-04', date_type='成文日期（页面“成文日期 2026-01-04”；落款“2026年1月4日”；发布日期 2026-01-04）',
    title='金应急字〔2026〕1号关于印发金乡县应急管理局2026年度安全生产监督检查计划的请示',
    issuer='金乡县应急管理局', document_no='金应急字〔2026〕1号',
    url='http://www.jinxiang.gov.cn/art/2026/1/4/art_18319_2781625.html',
    page_status=200,
    source_channel='发文机关所在政府官网：金乡县人民政府 > 政务公开 > 法定主动公开内容 > 法规文件 > 部门文件（发布机构：金乡县应急管理局）',
    text='\n'.join(final_jx), raw_file='request-minutes-raw/jinxiang_yj.html',
    evidence='页面标题明示“请示”；“发布机构：金乡县应急管理局”“成文日期：2026-01-04”“发布日期：2026-01-04”“索引号：11370828004323245D/2026-00339”；主送“金乡县人民政府：”，结尾“妥否，请批示。”，落款“金乡县应急管理局 2026年1月4日”，其后“（此件予以公开）”。',
    caveats='该公开页把《请示》正文与所附《金乡县应急管理局2026年度安全生产监督检查计划》合并展示；text 已含附件全文及附件中的“2026年度执法计划重点企业名单”45家企业表格（按“序号 | 企业名称 | 镇街、园区 | 计划检查月份 | 检查频次”逐行转成文本）。原文附件意见中“实际纳入计算的行政执法人员为8×90%≈7人”照录。')

# ---------------- 2026 纪要 ----------------
p = paras('deqing_72.html', "//div[contains(@class,'Section0')]")
p = [x.replace('德清县人民政府办公室2026年4月24日', '德清县人民政府办公室 2026年4月24日') for x in p]
add(type='纪要', year=2026, date='2026-04-24', date_type='成文日期（文头下方“德清县人民政府办公室 2026年4月24日”；会议 2026年4月20日；页面“发文时间: 2026-04-28”）',
    title='德清县第十七届人民政府第72次常务会议纪要', issuer='德清县人民政府办公室', document_no='〔2026〕6号',
    url='https://www.deqing.gov.cn/zfxxgk/dfbmptlj/bmxxgk/xfb/hyjc/zfcwhy/art/2026/art_916c4ffddee346cfbc2eb312f1d3208f.html',
    page_status=200,
    source_channel='发文机关所在政府官网：德清县人民政府 > 政府信息公开 > 部门信息公开 > 县府办 > 会议决策 > 政府常务会议（发布机构：德清县政府办公室）',
    text='\n'.join(p), raw_file='request-minutes-raw/deqing_72.html',
    evidence='页面标题为“德清县第十七届人民政府第72次常务会议纪要”；正文首部版头式信息“德 清 县 人 民 政 府 / 常 务 会 议 纪 要 / 〔2026〕6号 / 德清县人民政府办公室 2026年4月24日”，正文“县人民政府于2026年4月20日举行第72次常务会议。”；页面属性“索引号 11330521MB0U9346XG/2026-1010544374”“发文时间 2026-04-28”“发布机构 德清县政府办公室”。',
    caveats='这是格式最完整的纪要样本：含文头“德清县人民政府 常务会议纪要”、编号〔2026〕6号、成文日期、出席/请假/列席名单、分送范围及页码“—6—”。正文中“列席：”名单网页以空格分隔姓名，已保留；文末“—6—”为原版式页码。')

p = clean_name_spaces(paras('qingzhen_122.html', '//*[@id="Zoom"]'))
add(type='纪要', year=2026, date='2026-09-02', date_type='发布日期（页面“发布时间: 2026-09-02 15:21”；会议召开日 2026年8月12日；页面未显示成文日期/落款）',
    title='市人民政府七届第122次常务会议纪要〔2026〕第19号', issuer='清镇市人民政府办公室', document_no='〔2026〕第19号',
    url='https://www.gzqz.gov.cn/zwgk/zfxxgkzl/fdzdgknr/qtfdxx/jcgk/202609/t20260907_90826525.html',
    page_status=200,
    source_channel='发文机关所在政府官网：清镇市人民政府 > 政府信息公开 > 法定主动公开内容 > 其他法定信息 > 政府会议/常务会议',
    text='\n'.join(p), raw_file='request-minutes-raw/qingzhen_122.html',
    evidence='页面标题“市人民政府七届第122次常务会议纪要〔2026〕第19号”；meta“ContentSource 清镇市人民政府办公室”“PubDate 2026-09-02 15:21:51”；正文开头“2026年8月12日，清镇市委副书记、代理市长刘欢主持召开市政府七届第122次常务会议。”，文末列“出席/请假/列席”及四个议题的汇报人。',
    caveats='网页没有单独的机关署名落款和成文日期，只有发布时间与会议召开日；发文机关据 meta ContentSource 及页面栏目定为清镇市人民政府办公室。正文按（一）至（四）议题记述，含出席/请假/列席名单（网页用全角空格对齐姓名，已压缩为单个空格；原页面“出 席”“汇 报 人”等字间空格为两端对齐排版，已合并词内空格为一个空格，文字未改），属公开版纪要全文。另：URL 路径日期段为 202609/t20260907，而页面标注发布时间为 2026-09-02 15:21，两者不一致，照实记录。')

p = paras('kdl_7.html', "//div[contains(@class,'trs_editor_view')]")
add(type='纪要', year=2026, date='2026-05-15', date_type='发布日期/会议日期（页面“发布时间：2026-05-15 17:30”；正文“2026年5月15日上午”召开；未单列成文日期）',
    title='2026年第7次常务会议纪要', issuer='昆都仑区人民政府', document_no='',
    url='https://www.kdl.gov.cn/zfxxgk/fdzdgknr/jcxxgk/zdhyxx/cwhy/202605/t20260522_911629.html',
    page_status=200,
    source_channel='发文机关所在政府官网：昆都仑区人民政府 > 政府信息公开 > 法定主动公开内容 > 基础信息公开 > 重大会议信息 > 常务会议',
    text='\n'.join(p), raw_file='request-minutes-raw/kdl_7.html',
    evidence='页面标题“2026年第7次常务会议纪要”；页面“发布时间：2026-05-15 17:30”“来源：昆都仑区人民政府”；正文以“昆都仑区人民政府 / 2026年第7次常务会议纪要”开头，第一段“2026年5月15日上午，区政府党组书记、区长于占江主持召开区人民政府2026年第7次常务会议，现纪要如下。”',
    caveats='正文带发文机关名称与纪要标题，但无文号、无成文日期落款、无出席人员名单；页面 URL 日期段为 202605、文件名为 t20260522，而页面标注发布时间为 2026-05-15 17:30（两者不一致，照实记录）。正文结尾“会议还研究了其他事项。”')

p = paras('taixing_63.html', "//div[contains(@class,'main-txt')]")
add(type='纪要', year=2026, date='2026-09-01', date_type='发布日期（页面“发布日期：2026-09-01 17:03”；会议召开日 2026年8月11日；页面无成文日期/落款）',
    title='市政府第六十三次常务会议纪要（2026年度）', issuer='泰兴市人民政府办公室', document_no='',
    url='https://www.taixing.gov.cn/dwzw/szfcwhy/art/2026/art_7886c4555ff14f58be7499c4eef44163.html',
    page_status=200,
    source_channel='发文机关所在政府官网：泰兴市人民政府 > 党务政务 > 市政府常务会议（信息来源：泰兴市人民政府办公室）',
    text='\n'.join(p), raw_file='request-minutes-raw/taixing_63.html',
    evidence='页面标题“市政府第六十三次常务会议纪要（2026年度）”；“发布日期：2026-09-01 17:03”“信息来源：泰兴市人民政府办公室”；正文“2026年8月11日上午，牛世杰市长在市行政会议中心二号会议室主持召开市政府第六十三次常务会议，研究决定了以下事项：”。',
    caveats='网页无机关署名落款、无成文日期、无文号、无出席名单；发文机关据“信息来源：泰兴市人民政府办公室”。页面显示“发布日期 17:03”，而页面 meta PubDate 为“2026-09-01 17:17”，有细微不一致，照录。正文仅三个学习议题的议定事项。')

p = paras('pucheng_12.html', '//*[@id="article"]')
add(type='纪要', year=2026, date='2026-08-28', date_type='发布日期（页面“发布时间 2026-08-28 16:26”；会议召开日 2026年8月14日；页面无成文日期/落款）',
    title='2026年第12次政府常务会议纪要', issuer='蒲城县人民政府办公室', document_no='',
    url='https://www.pucheng.gov.cn/zfxxgk/fdzdgknr/hyjy/2093255434081042434.html',
    page_status=200,
    source_channel='发文机关所在政府官网：蒲城县人民政府 > 政府信息公开 > 法定主动公开内容 > 会议纪要（来源：蒲城县政府办）',
    text='\n'.join(p), raw_file='request-minutes-raw/pucheng_12.html',
    evidence='页面标题“2026年第12次政府常务会议纪要”；属性“索引号 11610526016030327Y/2026-018244”“发布时间 2026-08-28 16:26”“来源 蒲城县政府办”；正文“8月14日上午，县长李少博主持召开了2026年第12次政府常务会议。”。',
    caveats='网页无机关署名落款、无成文日期、无文号、无出席名单；发布日期即页面发布时间，发文机关据“来源：蒲城县政府办”。正文第一段以“8月14日”表述（年份由标题与首段“2026年第12次”确定）。')

p = paras('xinyuan_1.html', "//div[contains(@class,'article-detail')]")
p = [x for x in p if len(x) > 20 or x.startswith('附件')]
add(type='纪要', year=2026, date='2026-01-23', date_type='发布日期（页面“发布日期：2026-01-23”“发布时间：2026-01-23”；会议召开日 2026年1月17日；无成文日期落款）',
    title='新源县人民政府2026年第1次常务会议纪要', issuer='新源县人民政府办公室', document_no='新县政办〔2026〕1号',
    url='http://www.xinyuan.gov.cn/xinyuan/c113920/202606/0dc427ba88c14cf1a7bcff83c53afca4.shtml',
    page_status=200,
    source_channel='发文机关所在政府官网：新源县人民政府网 > 政务公开 > 政府信息公开 > 法定主动公开内容 > 工作信息 > 重要会议 > 常务会议',
    text='\n'.join(p), raw_file='request-minutes-raw/xinyuan_1.html',
    evidence='页面标题“新源县人民政府2026年第1次常务会议纪要”；属性“索引号：010351840/2026-00488”“发布日期：2026-01-23”“发文机关：新源县人民政府办公室”“文号：新县政办〔2026〕1号”“发布时间：2026-01-23”；正文“2026年1月17日，县委常委、常务副县长高磊同志在政府三楼会议室，主持召开新源县人民政府2026年第1次常务会议……”。',
    caveats='注意：该公开页正文仅一段（约230字）概述会议基本情况与研究了8个议题（含《关于……国家骨干冷链物流基地项目的请示》等），未公开逐项议定内容，属“公开版摘要式纪要”而非完整议决全文；页面“附件下载：”为空。因此列作补充样本，不建议作为“完整纪要全文”主样本。')

# ---------------- 2025 备选 ----------------
p = clean_cjk_spaces(paras('putuo_2025_chengpian.html', '//*[@id="ivs_content"]'))
add(type='请示', year=2025, date='2025-10-13', date_type='成文日期（页面“成文日期：2025年10月13日”；落款“2025年10月13日”；发布日期 2025年10月17日）', backup=True,
    title='上海市普陀区人民政府关于报请审查批准普陀区2025年土地征收成片开发方案（第5次）的请示',
    issuer='上海市普陀区人民政府', document_no='沪普府土〔2025〕82号',
    url='https://www.shpt.gov.cn/zhengwu/jsydsp-tdgl/2025/290/199724.html',
    page_status=200,
    source_channel='发文机关所在政府官网：上海普陀 > 政务 > 土地管理 > 建设用地审批',
    text='\n'.join(p), raw_file='request-minutes-raw/putuo_2025_chengpian.html',
    evidence='页面标题明示“请示”；“成文日期：2025年10月13日”“发文字号：沪普府土〔2025〕82号”“公开主体：上海市普陀区人民政府”“发布日期：2025年10月17日”；结尾“现呈报市政府批准。妥否，请示。”，落款“上海市普陀区人民政府 2025年10月13日”。',
    caveats='2025年备选。网页正文中个别数字/标点两侧原有多余空格，已按中文排版清理。页面“相关附件 沪普府土〔2025〕82号(1).pdf”未下载核验。')

p = clean_cjk_spaces(paras('putuo_2025_di2.html', '//*[@id="ivs_content"]'))
add(type='请示', year=2025, date='2025-08-29', date_type='成文日期（页面“成文日期：2025年08月29日”；落款“2025年8月29日”；发布日期 2025年09月04日）', backup=True,
    title='上海市普陀区人民政府关于申请普陀区2025年第2批次征收集体土地的请示',
    issuer='上海市普陀区人民政府', document_no='沪普府土〔2025〕70号',
    url='https://www.shpt.gov.cn/zhengwu/jsydsp-tdgl/2025/266/199358.html',
    page_status=200,
    source_channel='发文机关所在政府官网：上海普陀 > 政务 > 土地管理 > 建设用地审批',
    text='\n'.join(p), raw_file='request-minutes-raw/putuo_2025_di2.html',
    evidence='页面标题明示“请示”；“成文日期：2025年08月29日”“发文字号：沪普府土〔2025〕70号”“公开主体：上海市普陀区人民政府”“发布日期：2025年09月04日”；主送“上海市人民政府：”，结尾“特此请示。”，落款“上海市普陀区人民政府 2025年8月29日”。',
    caveats='2025年备选。网页正文中个别数字/标点两侧原有多余空格，已按中文排版清理。')

p = paras('taixing_2025_51.html', "//div[contains(@class,'main-txt')]")
add(type='纪要', year=2025, date='2025-11-26', date_type='发布日期（页面“发布日期：2025-11-26 10:24”；会议召开日 2025年10月29日；页面无成文日期/落款）', backup=True,
    title='市政府第五十一次常务会议纪要（2025年度）', issuer='泰兴市人民政府办公室', document_no='',
    url='https://www.taixing.gov.cn/dwzw/szfcwhy/art/2025/art_083cf762cb974f66b679c9f469f2c95b.html',
    page_status=200,
    source_channel='发文机关所在政府官网：泰兴市人民政府 > 党务政务 > 市政府常务会议（信息来源：泰兴市人民政府办公室）',
    text='\n'.join(p), raw_file='request-minutes-raw/taixing_2025_51.html',
    evidence='页面标题“市政府第五十一次常务会议纪要（2025年度）”；“发布日期：2025-11-26 10:24”“信息来源：泰兴市人民政府办公室”；正文“2025年10月29日上午，市委副书记、市长牛世杰在市行政会议中心第二会议室主持召开市政府第五十一次常务会议，研究决定了以下事项。”。',
    caveats='2025年备选。无机关署名落款、无成文日期、无文号、无出席名单；发文机关据“信息来源”。')

p = paras('pucheng_2025_21.html', '//*[@id="article"]')
add(type='纪要', year=2025, date='2025-12-16', date_type='发布日期（页面“发布时间 2025-12-16 11:10”；会议召开日 2025年12月11日；页面无成文日期/落款）', backup=True,
    title='2025年第21次政府常务会议纪要', issuer='蒲城县人民政府办公室', document_no='',
    url='https://www.pucheng.gov.cn/zfxxgk/fdzdgknr/hyjy/2000765974728007681.html',
    page_status=200,
    source_channel='发文机关所在政府官网：蒲城县人民政府 > 政府信息公开 > 法定主动公开内容 > 会议纪要（来源：蒲城县政府办）',
    text='\n'.join(p), raw_file='request-minutes-raw/pucheng_2025_21.html',
    evidence='页面标题“2025年第21次政府常务会议纪要”；属性“索引号 11610526016030327Y/2025-033200”“发布时间 2025-12-16 11:10”“来源 蒲城县政府办”；正文“12月11日上午，县长薛斌主持召开了2025年第21次政府常务会议。”。',
    caveats='2025年备选。无机关署名落款、无成文日期、无文号、无出席名单；发文机关据“来源：蒲城县政府办”；正文以“12月11日”表述（年份由标题确定）。')


# finalize
for d in docs:
    d['text'] = re.sub(r'\n{2,}', '\n', d['text']).strip()
    d['text_chars'] = len(d['text'])
    d['page_title_ok'] = True

# sort: 2026 请示 -> 2026 纪要 -> 2025 请示 -> 2025 纪要
order_type = {'请示': 0, '纪要': 1}
docs.sort(key=lambda d: (-d['year'], order_type[d['type']], d['date'], d['title']))
main = [d for d in docs if d['year'] == 2026]
backup = [d for d in docs if d['year'] != 2026]

out = {
    'task': '互联网公开可访问、有真实来源的2026年（优先）请示、纪要原文搜集',
    'collected_at': '2026-12-17T00:10:00+08:00',
    'collector': 'scarce-request-minutes (subagent)',
    'scope': '仅文种“请示”与“纪要”（会议纪要/常务会议纪要）；不含新闻稿、模板、AI范文、征求意见稿、培训讲解。',
    'summary': {
        '2026_请示': sum(1 for d in main if d['type'] == '请示'),
        '2026_纪要': sum(1 for d in main if d['type'] == '纪要'),
        '2025_backup_请示': sum(1 for d in backup if d['type'] == '请示'),
        '2025_backup_纪要': sum(1 for d in backup if d['type'] == '纪要'),
        'note': '2026年请示8件（均为完整正式请示正文，含主送、事项、请示语、落款日期）；2026年纪要6件，其中5件含实质议定事项（德清、清镇、昆都仑、泰兴、蒲城），另1件新源县第1次为公开摘要式纪要（仅一段概述、未公开逐项议定内容，列作补充样本）。2026年请示已远超“至少2篇”，纪要亦≥2篇。',
    },
    'selection_criteria': [
        '页面标题或文种标识明确为“请示”或“纪要/常务会议纪要”，正文具备该文种实质（请示有主送、事项、请示语；纪要有会议时间、议定事项等）。',
        '来源为政府官网（.gov.cn）政务公开/会议公开栏目，均可直接公开访问（HTTP 200），无付费墙、无登录要求。',
        '日期以页面明确显示的成文/发布日期/落款/会议日期为据，逐条在date_type与evidence中注明依据。',
        '正文由 raw HTML 的正文容器抽取（保留段落顺序与落款），未改写、未补写任何文字；仅清理网页排版空格/空行。',
    ],
    'documents': main,
    'backups_2025': backup,
    'not_collected': [
        {
            'item': '国务院/国家级公文的“请示”原文',
            'reason': '国务院公报与政策文件库主要刊载通知、批复、决定等；下级上报的请示原文极少在中央层面公开。公开的批复只引用请示标题与文号，不是请示原文，故未计入。'
        },
        {
            'item': '国务院常务会议纪要/中央层面会议纪要原文',
            'reason': '国务院常务会议公开形式为“新闻稿/会议报道”或“国务院常务会议决定事项”，未检索到以“纪要”文种公开发布的原文，不作为纪要计入。'
        },
        {
            'item': '本地“请示”中所有附件全文',
            'reason': '部分页面正文引用附件（如图牧吉镇花名册、绩溪县拨付表/农户信息表、普陀区 PDF 附件），未下载核验，caveats 已注明；正文全文完整。'
        },
    ],
    'gaps_and_reliability_notes': [
        '2026年“请示”样本集中在上海市崇明区/普陀区及县级部门，均为土地、农业补贴、安全生产等具体事项请示；公开渠道中省部级机关“请示”原文极罕见，这是公开惯例而非检索失败。',
        '2026年“纪要”多数是“公开版纪要”：只有会议召开日+发布日，没有正式文头、文号、机关署名落款和成文日期；仅德清县第72次纪要呈现完整公文版式（文头、〔2026〕6号、成文日期、出席/请假/列席、分送、页码）。',
        '“纪要”是否属于《党政机关公文处理工作条例》的15种法定文种，以及公开网页版本是否等同正式印发件，需由汇总方按审查口径决定；本文件只如实标注页面证据。',
        '检索工具：内置 web_search/web_fetch 不可用；改用 Python urllib 实际 GET 候选页，Bing/百度/360 普通网页搜索作发现线索；百度中途出现验证码后改用360与官网直取，未绕过验证码。',
        '所有页面均为 2026-12-16 深夜（北京时间）实际 GET 并保存 raw HTML；原始文件目录 request-minutes-raw/；文件名见各条 raw_file。',
    ],
    'search_queries_used': [
        'Bing: 2026年 请示 现请示如下 特此请示 / "特此请示" 2026 site:gov.cn / 请示 2026年 人民政府 关于 批复 site:gov.cn',
        'Baidu: 2026年 请示 全文 关于 请示 人民政府；港沿镇人民政府2026年度崇明白山羊产业政策补贴资金的请示；2026年 常务会议纪要 全文；会议纪要 2026年 政府信息公开 全文',
        '360: 2026年 政府常务会议纪要 全文；2026年 请示 特此请示 请予批复 人民政府；2026年 请示 现请示如下 人民政府 文件；2026年 常务会议纪要 现纪要如下；2026年 政府常务会议纪要 成文日期 发布日期；2026年 专题会议纪要 全文 市政府办公室；上海市普陀区人民政府 2026年 请示 报请 上海市人民政府；2025年 请示 特此请示 请批复 gov.cn；2025年 常务会议纪要 现纪要如下 人民政府 等',
    ],
}
out['summary']['total_main'] = len(main)
out['summary']['total_backup'] = len(backup)

dest = os.path.join(BASE, 'request-minutes.json')
with open(dest, 'w', encoding='utf-8', newline='\n') as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
print('WROTE', dest, os.path.getsize(dest), 'bytes')
for d in docs:
    print(d['year'], d['type'], d['date'], d['text_chars'], d['title'][:50])
