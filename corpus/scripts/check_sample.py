import sys,json,collections,re
sys.stdout.reconfigure(encoding='utf-8')
p=r"D:\SkillProjects\government-official-document-skill\corpus\beijing_sample.jsonl"
rows=[json.loads(x) for x in open(p,encoding='utf-8')]
for r in rows:
    print(r['id'],r['list_date'],r['written_date'],r['org'],r['document_no'],r['body_chars'],r['warnings'],r['url'])
    print('  title:',r['title'][:100]); print('  body:',r['body'][:250].replace('\n',' / ')); print('  attachments:',r['attachment_links'][:2]); print('  meta fields:',list(r['fields'].items())[:3])
print('short bodies',sum(r['body_chars']<100 for r in rows),'dates_mismatch',sum(1 for r in rows if r['list_date']!=r['written_date']))
