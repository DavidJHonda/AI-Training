D=output/editorial-review/understand-ai/embeddings-detail
P=.video-venv/bin/python
$P scripts/video/transition_guard.py "$D/embeddings.mp4" --outdir "$D/guard" --boundary 32:opening --boundary 64:tokens --boundary 1310:ratings --boundary 2423:colas --boundary 2667:pause --boundary 3326:drink --boundary 3491:embedding --boundary 3926:dimensions --boundary 4118:training --boundary 4274:decimals --boundary 4965:fragments --boundary 5142:examples --boundary 5317:closing --boundary 5561:outro --boundary 5570:hold
