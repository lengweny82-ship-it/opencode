import json,csv,re

def write_outputs(R,DATA,COLORS,LANGS,COMMON,lines):
 records={};validation=[];taglines=['# التاجات فقط — Agent Christmas Vol.21 — elmestka','','كل قائمة فيها Main Tag واحد و14 Supporting Tags. elmestka موجود بالفعل ضمن الـ14؛ لا تحتاج تضيفه مرة تانية. التاجات غير مقيدة بعدد كلمات، لكن كل تاج أقل من 50 حرف.',''];tagrows=[]
 for slug,entries in DATA:
  lines.extend([f'## {slug}','']);taglines.extend([f'## {slug}','']);records[slug]={}
  for lang,(title,main,specific,desc) in zip(LANGS,entries):
   tags=[s.strip() for s in (specific+', '+COMMON[lang]).split(',')]
   assert 4<=len(title.split())<=8,(slug,lang,'title',len(title.split()))
   assert len(tags)==14,(slug,lang,'tag count',len(tags))
   assert len(set(t.casefold() for t in tags+[main]))==15,(slug,lang,'duplicate tags')
   assert all(0<len(t)<50 for t in tags+[main]),(slug,lang,[(t,len(t)) for t in tags+[main] if len(t)>=50])
   assert tags.count('elmestka')==1,(slug,lang,'brand missing')
   records[slug][lang]=dict(title=title,main_tag=main,supporting_tags=tags,description=desc)
   validation.append(dict(design=slug,language=lang,title_words=len(title.split()),supporting_count=14,brand_tag='elmestka',brand_count=1,tags=[dict(tag=t,characters=len(t),words=len(t.split())) for t in [main]+tags]))
   lines.extend([f'### {lang}',''])
   for label,text in [('Title',title),('Main Tag',main),('Supporting Tags',', '.join(tags)),('Description',desc)]:lines.extend([f'**{label}**','```text',text,'```',''])
   taglines.extend([f'### {lang}','','**Main Tag**','```text',main,'```','','**Supporting Tags — 14 including elmestka**','```text',', '.join(tags),'```','']);tagrows.append([slug,lang,main,', '.join(tags),'elmestka'])
 assert len(validation)==40 and sum(len(v['tags']) for v in validation)==600
 assert not re.search('[\u0600-\u06ff]',json.dumps(records,ensure_ascii=False))
 md='\n'.join(lines);(R/'redbubble-listing-copy.md').write_text(md,encoding='utf-8');plain=md.replace('```text\n','').replace('```\n','').replace('**','').replace('### ','LANGUAGE: ').replace('## ','DESIGN: ').replace('# ','')
 (R/'Listing_Copy_EN_DE_FR_ES.txt').write_text(plain,encoding='utf-8');(R/'listings.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8');(R/'tags-only.md').write_text('\n'.join(taglines),encoding='utf-8');(R/'Tags_Only_EN_DE_FR_ES.txt').write_text('\n'.join(taglines).replace('```text\n','').replace('```\n','').replace('**',''),encoding='utf-8')
 with (R/'Tags_Only_EN_DE_FR_ES.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(['Design','Language','Main tag','14 supporting tags','Included shop tag']);w.writerows(tagrows)
 report=dict(total_tags=600,total_listing_sets=40,word_limit=None,character_limit_exclusive=50,brand='elmestka',brand_occurrences=40,maximum_words_observed=max(t['words'] for v in validation for t in v['tags']),validation=validation)
 (R/'tag-validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
 colorlines=['# ألوان التيشيرتات — Agent Christmas Vol.21 — elmestka','','الأكواد مرجع شاشة وليست ضمانًا لتوفر نفس درجة القماش. اختار أقرب درجة متاحة وراجع معاينة المنتج. دي ألوان القماش مش خلفيات مطبوعة داخل الصور.','','| رقم | التصميم | لون اللبس | HEX | السبب |','|---|---|---|---|---|']+['| '+' | '.join(row)+' |' for row in COLORS]
 (R/'garment-colors.md').write_text('\n'.join(colorlines),encoding='utf-8');(R/'Garment_Colors.txt').write_text('\n'.join(['ألوان التيشيرتات — طابق رقم التصميم','الأكواد مرجع شاشة؛ راجع المعاينة واختار أقرب درجة متاحة.','']+[' | '.join(row) for row in COLORS]),encoding='utf-8')
 with (R/'Garment_Colors.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(['Design','Artwork','Garment color','HEX','Reason']);w.writerows(COLORS)
 summary=['# العناوين والألوان مجمعة — Agent Christmas Vol.21 — elmestka','','١٠ تصاميم كريسماس كيوت ومضحكة. العناوين بالأربع لغات مع ألوان القماش المقترحة وأكواد HEX. اسم المتجر elmestka موجود بالفعل في تاجات كل تصميم.','','| رقم | التصميم | العنوان الإنجليزي | لون اللبس | HEX |','|---|---|---|---|---|'];rows=[]
 for (slug,entries),(num,name,color,hx,reason) in zip(DATA,COLORS):
  titles=[e[0] for e in entries];summary.append('| '+' | '.join([num,name,titles[0],color,hx])+' |');rows.append([num,name]+titles+[color,hx])
 for row in rows:
  num,name,*rest=row;summary.extend(['',f'## {num} — {name}','',f'لون اللبس: {rest[4]} — `{rest[5]}`',''])
  for lang,title in zip(LANGS,rest[:4]):summary.extend([f'**{lang}**','```text',title,'```',''])
 summary.extend(['---','','رسوم مولدة بالذكاء الاصطناعي ومكبرة. البيانات ليست فحصًا للحقوق أو ضمان مبيعات. أكواد الألوان مرجع شاشة.']);sm='\n'.join(summary);(R/'titles-and-colors.md').write_text(sm,encoding='utf-8');(R/'Titles_And_Colors_EN_DE_FR_ES.txt').write_text(sm.replace('```text\n','').replace('```\n','').replace('**','').replace('`',''),encoding='utf-8')
 with (R/'Titles_And_Colors_EN_DE_FR_ES.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(['Design','Artwork','English title','German title','French title','Spanish title','Garment color','HEX']);w.writerows(rows)
 print('VALIDATED: 40 titles (4–8 words), 600 unique-in-set tags (<50 characters); no word cap; elmestka in all 40 sets. Maximum observed words:',report['maximum_words_observed'])
