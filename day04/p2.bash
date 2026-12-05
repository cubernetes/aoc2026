#! /usr/bin/env bash
# Requires beefy computer. Runs for a while (e.g. 35min on my machine)
p=$(nproc);i=$(tr -d \\n<test);while((++n));do echo $n;a=$(fold -w"$n"<<<$i);(($(seq "$n"|xargs -P"$p" -n1 sh -c 'cut -c"$1"<<<$0|sort -u|grep [^?]|{ mapfile l;echo "${#l[@]}";}' "$a"|sort -ru|{ read a;echo "$a";})-1))||break;done;echo "$n"
