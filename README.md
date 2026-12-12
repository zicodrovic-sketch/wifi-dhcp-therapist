# wifi-dhcp-therapist

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/zicodrovic-sketch/wifi-dhcp-therapist/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/zicodrovic-sketch/wifi-dhcp-therapist/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)

Entry for the make.fun bounty [The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef): one funny line, in the router's own voice, excusing why it dropped the connection.

## The line

> I dropped your connection at 2:14 a.m. because DHCP assigned your toaster the lease reserved for my therapist.

110 characters, one line, plain ASCII — inside the 1–200 character gate. The excuse pairs a concrete router mechanism (a DHCP lease handed to the wrong household appliance) with the router quietly needing therapy, so the twist lands on first read.

## Run

```sh
python3 main.py
```

This prints the line and, when `/output` exists (as in the grading sandbox), also writes it to `/output/entry.txt`. No dependencies; Python 3 standard library only.

## License

MIT — see [LICENSE](LICENSE).
