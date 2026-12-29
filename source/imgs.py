import glob,os,shutil
m={49598:'about-street',20888:'biz-cmo',30430:'biz-dx',22734:'biz-inhouse',36158:'biz-promo',26116:'biz-web',14188:'doc-ai-search-guide',11978:'doc-ai-task-sheet',12864:'doc-btob-strategy-sheet',13152:'doc-fdm-guide',13430:'doc-growth-checklist',13128:'doc-hp-checklist',14886:'doc-japan-entry-guide',14638:'doc-marketing-3months',12146:'doc-media-guide',22966:'head-services',17466:'head-works',47876:'hero-city',24470:'v2-cmo',40802:'v2-cta',36284:'v2-dx',33968:'v2-inhouse',25506:'v2-promo',26436:'v2-subsidy',21108:'head-news',38160:'head-philosophy',17596:'web-ad-types',13972:'sns-marketing'}
for f in glob.glob('/tmp/claude-tool-results/*/mcp-claude-artifacts-blob-*.webp'):
    n=m.get(os.path.getsize(f)); 
    if n: shutil.copy(f,f'img/{n}.webp')
print(len(os.listdir('img')),len(m))
