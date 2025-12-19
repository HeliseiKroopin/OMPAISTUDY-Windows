#!/bin/bash

LOGIN_URL="https://api.aistudy.uz/api/StudyAILms/Account/Login"

read -p "Username: " USERNAME
read -s -p "Password: " PASSWORD
echo

RESP=$(curl -s -X POST "$LOGIN_URL" \
  -H "Content-Type: application/json" \
  -d @- <<EOF
{
  "username": "$USERNAME",
  "password": "$PASSWORD",
  "remember": false
}
EOF
)

# jq ishlatmasdan token olish
TOKEN=$(echo "$RESP" | grep -oP '"token"\s*:\s*"\K[^"]+')
# Agar Git Bash-da grep -P ishlamasa, sed bilan:
# TOKEN=$(echo "$RESP" | sed -n 's/.*"token":"\([^"]*\)".*/\1/p')

if [ -z "$TOKEN" ] || [ "$TOKEN" = "null" ]; then
  echo "❌ Token topilmadi"
  echo "$RESP"
  exit 1
fi

echo "✅ Token: $TOKEN"
