# trc_navigation

走行計画・追従：経路計画（DWA＋グリッド A*＋高さの地図）・安全停止・ミッション（ウェイポイント・マーカーの探索）。/cmd_vel_auto を出す

鳥取ローバーチャレンジ 2027 のローバーのソフトの 1 機能（ROS 2 Jazzy）。
ワークスペースのそろえ方・ほかの機能とのつなぎ方（I/F 表）・試験の回し方は [trc2027-rover](https://github.com/Richiesss/trc2027-rover) を参照。

- ほかの機能とは**トピックだけ**でつなぐ（ほかの機能のファイルを import しない。`trc_msgs` だけ可、テストは `trc_sim` も可）
- トピック名・型を変えるときは、先に trc2027-rover の `docs/interface.md` を直す
