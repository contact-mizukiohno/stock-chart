# 株チャート帳

日本株のチャートを見るページ。GitHub が株価を定期的に取り直して、GitHub Pages に載せる。

- 自動更新: 平日の 9:11〜15:41 に 30 分ごと、16:16 に 1 回（日本時間。数分〜十数分遅れることがある）
- 更新の合図: GitHub の定時実行が 12/29 から来なくなったため、この PC の Windows のタスク「株チャート帳の更新」が同じ時刻に `trigger_update.py` を動かして合図を送る（PC の電源が入っていてサインインしている間だけ）。記録は `trigger_update.log`
- 手動更新: Actions →「株価を更新」→ Run workflow
- 銘柄を足す・外す: Run workflow のときに番号を入れる（カンマ区切り）
- 銘柄の一覧と株価データは合言葉で暗号化して置く（`symbols.enc`、`site/data/*.bin`）。合言葉は `python set_passphrase.py` で決める
- 株価は非公式の無料データで、リアルタイムではない
