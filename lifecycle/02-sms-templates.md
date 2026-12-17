# VALOR · SMS templates (draft)

Drafts only. Nothing has been sent. COMMUNITY.md says the SMS gateway exists but still needs a
drop-alert template and a consent flow. Links are placeholders.

## Rules these follow (COMMUNITY.md §10, BRAND.md §5)
- Send only after express written consent collected on the waitlist form (unticked by default).
- Quiet hours: 9am–8pm in the recipient's local time.
- STOP honoured instantly. HELP returns contact and opt-out info.
- No marketing texts to people who consented only to transactional messages.
- No fake urgency ("only 3 left") unless it is true. No verse beside a price or shop link.
- One CTA per message. Keep to one SMS segment (160 GSM-7 characters) where possible.

| ID | Trigger | Message | Chars* |
|---|---|---|---:|
| S-01 | Opt-in confirmed | `VALOR: You're on the list. Drop alerts + restocks only, a few msgs/month. Msg & data rates may apply. Reply HELP for help, STOP to opt out.` | ~136 |
| S-02 | Drop day | `VALOR: [DROP_NAME] is open. [N] pieces, [PRICE RANGE]. Early access link: [SHOP_URL] Reply STOP to opt out.` | varies |
| S-02b | Early access (referrers with 3+) | `VALOR: Early access is open for you, [FIRST_NAME]. [DROP_NAME] until [TIME]: [SHOP_URL] Reply STOP to opt out.` | varies |
| S-03 | Real restock only | `VALOR: [PIECE] is back in [SIZES]. [SHOP_URL] Reply STOP to opt out.` | varies |
| S-04a | Reply STOP | `VALOR: You're unsubscribed and won't get more texts. Reply START to resubscribe.` | ~78 |
| S-04b | Reply HELP | `VALOR: Help at [SUPPORT_EMAIL]. A few msgs/month. Msg & data rates may apply. Reply STOP to opt out.` | ~98 |

\*Counts are approximate; placeholders change the length. Check the final segment count in the gateway before sending.

## Consent wording for the waitlist form (draft)
> ☐ Text me drop alerts and restocks from VALOR. A few messages a month. Msg & data rates may apply.
> Reply STOP to opt out, HELP for help. Consent is not a condition of purchase.

Store the consent timestamp, the form version and the wording shown, so consent can be proven later.
