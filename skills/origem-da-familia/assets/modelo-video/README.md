# Vídeo da história da família (Remotion)

Criado pela skill `origem-da-familia`. Tudo o que é da família fica em `src/data/`:
story.json (cenas e narração), places/routes/context/zones/branches.json (mapa), meta.json (idioma e
textos da tela), credits.json (imagens), geo.json e timeline.json (gerados).

    npm run geo                                   # monta o mapa em volta dos lugares
    npm run check                                 # confere o roteiro com os dados
    npm run vo -- --engine piper --voice faber    # narração pt-BR local (ou --engine windows / --engine say)
    npm run dev                                   # pré-visualização no Remotion Studio
    npm run render                                # out/master.mp4
