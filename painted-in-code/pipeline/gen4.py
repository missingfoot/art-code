import sys;sys.path.insert(0,'.');from falrun import *
from concurrent.futures import ThreadPoolExecutor
J={
'peak':((1024,1280),"Sunrise on a lone pyramidal Alpine peak glowing pink and gold with alpenglow above a valley filled with rose-grey mist, American Romantic sublime landscape oil on canvas, 1875, in the manner of Albert Bierstadt. Tall dark fir trees on a rocky slope in the left foreground, a small waterfall, a large boulder in the middle ground, soft violet and rose sky with drifting clouds, glowing diffuse haze, three distinct planes from dark foreground to pale distance, visible brushwork, matte surface"),
'storm':((1536,1024),"A huge translucent wave rising in the foreground, its crest glowing turquoise-green where light passes through, a three-masted sailing ship heeling in the middle distance, Russian Romantic marine oil on canvas, 1850, in the manner of Ivan Aivazovsky. Low horizon, the sun breaking through dark storm clouds in gold and rose, sharp white spray, deep blue-green troughs, one dominant light source, visible brushwork, matte surface"),
'abbey':((1536,1024),"A Gothic cathedral with tall pale spires among autumn trees at sunset, a knight on a white horse and a small procession on a path in the foreground, a castle on a distant hill, golden sky with soft clouds, American Romantic landscape oil on canvas, 1837, in the manner of Thomas Cole. A large dark autumn oak framing the right side, goats resting on the grass, hazy blue mountains, warm amber light, visible brushwork, matte surface"),
'madonna':((1024,1280),"The Virgin Mary in prayer, head gently bowed, hands joined, deep ultramarine blue mantle over a red dress and a white veil, Italian Renaissance devotional oil on panel in the manner of Raphael and Sassoferrato. Half-length figure before an Umbrian landscape with a low horizon, pale blue sky with soft clouds, slender trees and distant blue hills, white lilies in a glass vase at the right, a white dove flying in the sky, soft sfumato modelling, porcelain skin, calm pyramidal composition, matte surface"),
}
def run(k):
    (w,h),p=J[k]
    g=call('fal-ai/flux-2-pro',{'prompt':p,'image_size':{'width':w,'height':h},'seed':1837,'output_format':'png'})
    u=g['images'][0]['url'];get(u,f'fal2/{k}.png')
    L=call('fal-ai/qwen-image-layered',{'image_url':u,'num_layers':5,'output_format':'png'},600)
    for i,im in enumerate(L['images']):get(im['url'],f'fal2/{k}_L{i}.png')
    return k,len(L['images'])
with ThreadPoolExecutor(4) as ex:
    for r in ex.map(run,J):print(r,flush=True)
