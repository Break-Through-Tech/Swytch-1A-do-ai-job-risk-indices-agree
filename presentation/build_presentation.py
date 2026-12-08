from pathlib import Path
from copy import deepcopy
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION

root=Path(__file__).resolve().parents[1]
p=Presentation(root/'presentation/swytch-BTT-template.pptx')
# Preserve the template masters, theme and logo positions while replacing samples.
for sid in list(p.slides._sldIdLst)[1:]:
 p.part.drop_rel(sid.rId)
 p.slides._sldIdLst.remove(sid)
FONT='Plus Jakarta Sans'
INK='183D32'
slides=[]

def fill(shape,text,size=None):
 shape.text=text
 for para in shape.text_frame.paragraphs:
  for run in para.runs:
   run.font.name=FONT
   if size: run.font.size=Pt(size)

def new(title,kicker=''):
 s=p.slides.add_slide(p.slide_layouts[6])
 for sh in s.shapes:
  if sh.has_text_frame:
   if sh.placeholder_format.idx==0: fill(sh,kicker,14)
   elif sh.placeholder_format.idx==1: fill(sh,title,30)
 # Template layouts differ in placeholder index, use actual order below.
 texts=[x for x in s.shapes if x.has_text_frame]
 if len(texts)>=2:
  fill(texts[0],kicker,14);fill(texts[1],title,30)
 slides.append(s)
 return s

def box(s,text,x,y,w,h,size=23,color=INK):
 sh=s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
 fill(sh,text,size)
 sh.text_frame.word_wrap=True
 for para in sh.text_frame.paragraphs:
  para.space_after=Pt(10)
  for r in para.runs:r.font.color.rgb=RGBColor.from_string(color)
 return sh

def notes(s,speaker,script,simple,source):
 if s.notes_slide.notes_text_frame is None:
  fresh=Presentation().slides.add_slide(Presentation().slide_layouts[6]).notes_slide
  body=next(sh for sh in fresh.shapes if sh.is_placeholder and sh.placeholder_format.type==2)
  s.notes_slide.shapes._spTree.insert_element_before(deepcopy(body._element), 'p:extLst')
 s.notes_slide.notes_text_frame.text=f'Presenter — {speaker}\n\nREAD-ALOUD SCRIPT\n{script}\n\nPLAIN-LANGUAGE GUIDE\n{simple}\n\nSOURCES\n{source}'
 return dict(speaker=speaker,script=script,simple=simple,source=source)
entries=[]
s=p.slides[0];slides.append(s)
texts=[x for x in s.shapes if x.has_text_frame]
for sh,t in zip(texts,['Do AI-risk indices agree?','What the findings mean for career guidance at swytch.careers','Eniola Akinpelumi, Samarth Mathur, Elizabeth Gorman, Staneisha Chambers\nBreak Through Tech AI Studio · December 2026']):fill(sh,t)
entries.append(notes(s,'Eniola Akinpelumi',
'Our project asks whether different AI-risk measures tell the same story about occupations. We compared their rankings and then modeled where they disagree. For swytch.careers, the practical question is how much trust a career adviser should place in one number. Our main finding is that the answer depends on which measure produced it. Exposure is not predicted job loss. Samarth will explain what we compared.',
'Your job is to introduce the question. Exposure means work may be affected by AI. It does not give a person a chance of losing a job. The project compares occupation rankings. Hand over to Samarth.', 'milestone3_findings_memo.md'))
s=new('The measures ask different questions','Samarth Mathur')
box(s,'AIOE\nOverlap between occupational abilities and AI capabilities',.65,2,3.75,2.7)
box(s,'Eloundou beta\nPotential task-time savings with LLMs and supporting software',4.7,2,3.75,2.7)
box(s,'Frey–Osborne\nSusceptibility to broader computerisation',8.75,2,3.75,2.7)
box(s,'798 merged occupations • 663 in the common comparison sample',.65,5.3,12,1,23)
entries.append(notes(s,'Samarth Mathur',
'These measures cover related but different ideas. AIOE connects job abilities with AI capabilities. Eloundou beta considers task-time savings from language models and related software. Frey–Osborne comes from an older framework for broader computerisation. We harmonized occupation codes into the 2018 SOC system. We merged 798 occupations, and 663 had all scores needed for comparison. We compare percentile ranks because the original scales differ. Each occupation has equal weight. The 135 excluded occupations have insufficient coverage, so we leave their consensus tier blank.',
'Think of three measuring tools, each asking a different question about the same job. A percentile describes where a job sits compared with the other jobs. 663 is a count of occupations, not workers. Code crosswalks help connect older job codes to newer codes.', 'Challenge-Project-Overview.md; data/datasets/processed/agreement_sample_definition.md'))
s=new('Modern beta exposure rankings agree strongly','Samarth Mathur')
box(s,'Spearman rank correlation, 663 occupations',.65,1.7,12,.55,20)
rows=[('AIOE with Eloundou beta','0.863','0.867'),('AIOE with Frey–Osborne','−0.368','−0.368'),('Frey–Osborne with Eloundou beta','−0.267','−0.340')]
for x,t in [(0.65,'Comparison'),(8.3,'GPT-4'),(10.65,'Human')]:box(s,t,x,2.45,8 if x<1 else 2,.5,22)
for i,row in enumerate(rows):
 for x,t in zip([.65,8.3,10.65],row):box(s,t,x,3.2+i*.75,7.5 if x<1 else 2,.6,22)
box(s,'Label source changes the consensus tier for 73 occupations (11%).',.65,5.9,12,.6,22)
entries.append(notes(s,'Samarth Mathur',
'The two modern measures broadly agree when we use Eloundou beta. Their correlations with AIOE are about 0.86 under either label source. A correlation close to plus one means similar ordering. The negative values involving Frey–Osborne mean its ordering tends to run in the opposite direction. That is consistent with the measures using different definitions and vintages. The result also depends on the Eloundou variant. For alpha, the AIOE correlation is 0.429 with GPT-4 labels and 0.745 with human labels. Switching beta label sources changes the consensus tier for 73 occupations. An average tier can hide meaningful differences.',
'Plus one means the rankings line up. Zero means little rank association. Negative means they tend to order jobs in opposite directions. 0.86 is strong agreement about ordering. It is not 86 percent prediction accuracy. GPT-4 and human are alternative ratings of the Eloundou measure.', 'data/datasets/processed/pairwise_correlations.csv; tier_method_note.md'))
s=new('A High tier can hide a contested ranking','Samarth Mathur')
box(s,'Clinical and Counseling Psychologists',.65,1.7,12,.6,26)
for i,(label,value) in enumerate([('AIOE','98.87'),('Frey–Osborne','3.54'),('Eloundou beta, GPT-4','58.75'),('Eloundou beta, human','83.56')]):
 box(s,label,.65,2.6+i*.66,8,.55,22);box(s,value,9.4,2.6+i*.66,2,.55,24)
box(s,'Percentile ranks among 663 occupations. High tier, contested under both labels.',.65,5.55,12,1,21)
entries.append(notes(s,'Samarth Mathur',
'Psychologists make the issue concrete. AIOE places them near the top, at percentile 98.87, while Frey–Osborne places them near the bottom, at 3.54. Eloundou beta falls between those values and changes with the label source. The average gives a High tier, but the disagreement flag is contested. The flag screens for a rank gap above about 64.7 percentile points. It is an analyst-selected screening threshold. Credit Authorizers, Checkers, and Clerks provide a comparison. All four ranks are above 91, and the tier is Very High with an agreed flag. Even agreement leaves actual employment outcomes unresolved. Elizabeth will explain whether job characteristics help predict these disagreements.',
'The average can hide a large spread. Psychologists show that clearly. Contested means the indices are far apart, without proving that one is wrong. Agreed means the spread is smaller under our chosen rule. Neither label is a confidence probability.', 'occupation_case_studies.md; data/datasets/processed/agreement_confidence_validation.md'))
s=new('The forest explains about 36% of test variation','Elizabeth Gorman')
box(s,'Predicting disagreement from 40 grouped O*NET features',.65,1.7,12,.6,22)
for i,(t,a,b) in enumerate([('Target','Ridge R²','Forest R²'),('GPT-4','0.195','0.360'),('Human','0.208','0.364')]):
 for x,txt in zip([.65,5.1,9.3],[t,a,b]):box(s,txt,x,2.7+i*.8,3.6,.6,24)
box(s,'530 training / 133 test occupations\nForest error is about 17 percentile-rank points.',.65,5.35,12,1.1,22)
entries.append(notes(s,'Elizabeth Gorman',
'We defined disagreement as the gap between the highest and lowest of the three component ranks. We used 40 grouped O*NET features to predict that gap. We trained on 530 occupations and evaluated on 133 held-out occupations. Tuning and imputation used training data. The forest explains about 36 percent of the variation in test disagreement, compared with about 20 percent for ridge. Its typical error, measured by RMSE, is about 17 percentile-rank points. Removing the 13 occupations with largely missing features gives forest R-squared around 0.37 to 0.38. These results leave substantial disagreement unexplained. Cross-validation scores were higher than test scores, and that gap needs cautious interpretation. Staneisha will explain the remaining validation.',
'The model predicts how far apart the indices are for a job. It does not predict job loss. R-squared of 0.36 means it explains roughly 36 percent of the variation in this test set. Held-out means those occupations were kept out of training. RMSE gives the size of prediction errors in the target units.', 'data/datasets/processed/task19_model_comparison.csv; task19_random_forest.md'))
s=new('Feature validation remains pending review','Staneisha Chambers')
box(s,'Planned check\nShuffle each feature in the test set and measure the loss in prediction quality.',.65,2,6,2.2,24)
box(s,'Stability check\nCompare seeds.\nCompare GPT-4 and human labels.',7.2,2,5.4,2.8,23)
box(s,'Feature-level conclusions await Staneisha’s reviewed results.',.65,5,12,.8,25)
entries.append(notes(s,'Staneisha Chambers',
'The next question is whether the same job characteristics consistently help the model predict disagreement. Permutation importance checks this by shuffling one feature at a time in the test set. If prediction quality drops, the feature contains useful information for that model. We also need to compare random seeds and GPT-4 versus human targets. My feature-level results remain pending review and publication, so this presentation does not name a verified leading feature. Related features can share importance. Also, AIOE already uses O*NET abilities, which means shared inputs can contribute to the association. These checks can support predictive interpretation, while causal claims require other evidence. Eniola will close with what this means for swytch.',
'Imagine mixing up one column of job information. If the model becomes worse, that column helped it. A seed controls the model’s random choices. We check several seeds to see whether the finding repeats. Avoid naming a top feature until the reviewed results are available.', 'GitHub issue #36; milestone3_handoff_plan.md. Task 20 work is excluded from this release at Eniola’s request.'))
s=new('Show the source and the disagreement','Eniola Akinpelumi')
box(s,'Alongside a consensus tier\nName the measure.\nShow ranks and disagreement.\nExplain gaps and label sensitivity.',.65,2,6.1,3.5,24)
box(s,'In the career conversation\nUse the result to discuss tasks, skills and the person’s context.\nExposure is not predicted job loss.',7.2,2,5.4,3.5,24)
entries.append(notes(s,'Eniola Akinpelumi',
'For swytch, we recommend showing the source of a score, its definition, and the component rankings alongside the consensus tier. When the measures disagree, make that visible. When changing labels changes the tier, explain that sensitivity. For missing occupations, show the coverage gap. An adviser speaking with a psychologist could say that the measures capture different kinds of change and then discuss the person’s actual tasks and responsibilities. A high exposure rank alone cannot determine whether someone should leave a career. Exposure is not predicted job loss.',
'Your closing message is that a score starts a conversation. The source tells us what it measures. The spread shows whether other measures agree. Connect the result to the person’s work before giving career advice.', 'milestone3_findings_memo.md'))
s=new('The release includes a raw-source rerun','Eniola Akinpelumi')
box(s,'Rebuild path\nIncluded source snapshots, code crosswalk, merged table, agreement analysis, then regression models.',.65,2,6.1,3,24)
box(s,'Release boundary\nTask 20 remains pending Staneisha’s review.\nOptional Task 21 is deferred.',7.2,2,5.4,3,24)
box(s,'Execution details and checks are recorded in reproducibility_report.md.',.65,5.6,12,.8,21)
entries.append(notes(s,'Eniola Akinpelumi',
'The repository includes an ordered runner that starts with the bundled raw source snapshots and rebuilds the analysis through the baseline and forest models. The verification report records the environment, commands, and comparison checks. This uses the included historical source files. Fresh downloads from the publishers can change over time and require a separate provenance check. Task 20 remains outside this release pending Staneisha’s review, and the optional Task 21 comparison is deferred. These boundaries are visible in the repository and findings memo. Thank you. We welcome questions about how swytch could communicate these results.',
'Reproducible means another person can run the same steps with the same inputs and check the results. We preserve the historical input versions. Task 20 remains a team follow-up. Check the verification report before describing the exact run status.', 'reproducibility_report.md; PORTFOLIO-GUIDE.md'))
# Ensure all authored copy uses the template font.
for s in p.slides:
 for sh in s.shapes:
  if sh.has_text_frame:
   for para in sh.text_frame.paragraphs:
    for r in para.runs:r.font.name=FONT
assert len(p.slides) == 8
assert all('PLAIN-LANGUAGE GUIDE' in slide.notes_slide.notes_text_frame.text for slide in p.slides)
p.save(root/'presentation/swytch_final_presentation.pptx')
out=['# Presenter guide\n\nSuggested speaking split for the four fellows. Julie Young is the challenge advisor. Plan about 10–12 minutes, then adjust after rehearsal. The timing is a planning assumption. Task 20 results await Staneisha’s review.\n', '| Presenter | Slides | Suggested time |', '| --- | --- | --- |', '| Eniola Akinpelumi | 1, 7–8 | 3 minutes |','| Samarth Mathur | 2–4 | 4 minutes |','| Elizabeth Gorman | 5 | 2 minutes |','| Staneisha Chambers | 6 | 1–2 minutes |']
for i,e in enumerate(entries,1):
 out += [f'\n## Slide {i} — {e["speaker"]}\n', '### Read-aloud script\n',e['script'],'\n### Simplified explanation\n',e['simple'],'\n### Evidence\n',e['source']]
(root/'presentation/presenter_guide.md').write_text('\n\n'.join(out))
print('Saved',len(p.slides),'slides and presenter guide')

for speaker in dict.fromkeys(e['speaker'] for e in entries):
    selected = [(i, e) for i, e in enumerate(entries, 1) if e['speaker'] == speaker]
    handout = [f"# {speaker} — presenting notes", "Read the simplified explanation first, then rehearse the script. The script appears in the deck's speaker notes too."]
    for i, e in selected:
        handout += [f"## Slide {i}", "### Understand your part", e['simple'], "### Read-aloud script", e['script'], "### Evidence", e['source']]
    filename = speaker.split()[0].lower() + '_presenter_notes.md'
    (root / 'presentation' / filename).write_text('\n\n'.join(handout) + '\n')
