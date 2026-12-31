import json,zipfile
src='/tmp/pack/ov/overrides/mods/Prominent-GLOBAL-MC1.20.1-4.2.0.jar'
out='/tmp/work/mythic_crystals_economy.zip'
P='data/prominent/prominent/trade_data_list/%s/treasurer.json'
files={'pack.mcmeta':json.dumps({"pack":{"pack_format":15,"description":"Mythic Upgrades: crystal blocks in crushing wheels, treasurer gives diamond ore for crystal shards"}},indent=2)}
gems='ametrine aquamarine jade peridot ruby sapphire topaz'.split()
for g in gems:
    s=f'mythicupgrades:{g}_crystal_shard'
    files[f'data/prom_crystals/recipes/crushing/{g}_crystal_block.json']=json.dumps({
      "fabric:load_conditions":[{"condition":"fabric:all_mods_loaded","values":["create","mythicupgrades"]}],
      "type":"create:crushing","ingredients":[{"item":f"mythicupgrades:{g}_crystal_block"}],
      "processingTime":150,"results":[{"item":s,"count":2},{"item":s,"chance":0.5}]},indent=2)
z=zipfile.ZipFile(src)
for t in('past','present'):
    d=json.loads(z.read(P%t));n=0
    for x in d['trades']:
        tr=x.get('trade') or {}
        ids=[i['id'] for i in tr.get('price_items',[])]
        if 'minecraft:amethyst_shard' in ids and any(i.startswith('mythicupgrades:') and i.endswith('_crystal_shard') for i in ids):
            assert tr['reward_items']==[{"id":"minecraft:diamond","Count":1}]
            tr['reward_items']=[{"id":"minecraft:diamond_ore","Count":1}];n+=1
    assert n==7,(t,n)
    files[P%t]=json.dumps(d,indent=2)
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as o:
    for k,v in files.items(): o.writestr(k,v)
print(len(files),'files')
