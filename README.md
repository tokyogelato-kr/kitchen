# 도쿄젤라또 주방 앱

화면 코드만 있는 저장소입니다. 레시피와 원가 데이터는 여기에 없습니다. (데이터는 Firebase Firestore, 로그인한 직원만)

- `index.html`, `boot.js` 등: 실제로 열리는 파일 (직접 고치지 말 것, `source/`에서 만들어짐)
- `config.js`: Firebase 연결 값
- `firestore.rules`: Firebase 콘솔에 넣은 보안 규칙 사본
- `source/app.html`: 화면 원본, `source/boot.js`: 로그인·저장·직원·백업, `source/build.py`: 합치는 스크립트, `source/deploy.sh`: 올리는 순서
