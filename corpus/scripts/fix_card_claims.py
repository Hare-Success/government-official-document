import sys,json
sys.stdout.reconfigure(encoding='utf-8')
r=r'D:\SkillProjects\government-official-document-skill\corpus\analysis\usage-cards.md'
t=open(r,encoding='utf-8').read()
t=t.replace('12篇中9篇为北京地区义务教育入学或招生类意见','12篇中7篇为北京地区教育入学或招生类意见，其余涉及城市发展、农业农村、住房与零工市场')
t=t.replace('报告正文可见“现将…报告如下”“受…委托”等引出语；但本库样本是大型年度报告，不能把其长篇幅、固定称谓视为所有报告的通用要求。','报告正文可见“受…委托”交代报告受托身份，两份计划与预算报告写明提请审议；本库未见正文直接使用“现将…报告如下”。三篇均为大型年度或专题报告，不能把长篇幅和固定称谓视为所有报告的通用要求。')
open(r,'w',encoding='utf-8').write(t); print('updated')
