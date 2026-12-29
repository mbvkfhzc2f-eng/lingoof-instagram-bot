#!/usr/bin/env bash
# Bir çalışma hata verince depoda kayıt (issue) açar; GitHub depo sahibine e-posta gönderir. İş düzelince kaydı kapatır.
#   bash haber.sh hata "Başlık"      bash haber.sh duzeldi "Başlık"
set -u
baslik="${2:-Instagram paylaşımı hata verdi}"
calisma="${GITHUB_SERVER_URL}/${GITHUB_REPOSITORY}/actions/runs/${GITHUB_RUN_ID}"
no="$(BASLIK="$baslik" gh issue list -R "$GITHUB_REPOSITORY" --state open --limit 100 --json number,title --jq '[.[] | select(.title == env.BASLIK)][0].number // empty')"
if [ "${1:-}" = hata ]; then
  metin="Bot bir saat içinde kendisi yeniden dener. Nedeni bu sayfadaki kırmızı satırda yazar: ${calisma}"
  if [ -n "$no" ]; then gh issue comment "$no" -R "$GITHUB_REPOSITORY" --body "$metin"
  else gh issue create -R "$GITHUB_REPOSITORY" --title "$baslik" --body "$metin"; fi
elif [ -n "$no" ]; then
  gh issue close "$no" -R "$GITHUB_REPOSITORY" --comment "Düzeldi: ${calisma}"
fi
exit 0   # haber verilemezse paylaşım işi bundan etkilenmesin
