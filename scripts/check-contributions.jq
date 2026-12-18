# Checks data/contributions.json before the workflow commits it.
# Every field the portfolio page reads, with its exact type. The page puts some
# of these values into HTML, so a string where a number belongs must not pass.
# Run: jq -e -f scripts/check-contributions.jq data/contributions.json
# Exit 0 = good. Anything else = don't commit.
def n: type == "number" and . == floor and . >= 0 and . < 10000000;
def ymd: type == "string" and test("^[0-9]{4}-[0-9]{2}-[0-9]{2}$");
def ym: type == "string" and test("^[0-9]{4}-[0-9]{2}$");
def y: type == "string" and test("^[0-9]{4}$");
(.user | type == "string" and test("^[A-Za-z0-9-]{1,39}$"))
and (.generated | ymd)
and (.days | type == "array" and length > 0 and length <= 400
     and all(.[]; (.date | ymd) and (.count | n) and (.level | IN(0, 1, 2, 3, 4))))
and (.stats | (.total | n) and (.active_days | n) and (.current_streak | n) and (.longest_streak | n)
     and (.best_day | (.date | ymd) and (.count | n))
     and (.busiest_month | (.month | ym) and (.count | n))
     and (.monthly | type == "object" and (to_entries | all(.[]; (.key | ym) and (.value | n)))))
and (.lifetime | (.total | n) and (.longest_streak | n) and (.since | n) and (.public_repos | n)
     and (.best_year | (.year | y) and (.count | n))
     and (.per_year | type == "object" and (to_entries | all(.[]; (.key | y) and (.value | n)))))
