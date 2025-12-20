import requests

# Tokenni oldindan olingan fayldan yoki boshqa joydan olishingiz mumkin
tokn = open("token.key").read().strip()

def view1(id, ):
    url = f"https://api.aistudy.uz/api/StudyAILms/Progress/StartCourseProgress?courseId={id}"

    headers = {
        "Accept": "application/json, text/plain, */*",
        "Content-Type": "application/json",
        "Authorization": f"Bearer {tokn}",
        "Origin": "https://omp.aistudy.uz",
        "Referer": "https://omp.aistudy.uz/",
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) Chrome/143.0.0.0"
    }

    payload = {}  # --data '{}' bilan bir xil

    try:
        response = requests.post(url, headers=headers, json=payload, timeout=10)
        response.raise_for_status()  # agar HTTP error bo‘lsa Exception tashlaydi
        print(response.json())       # javobni JSON formatida chiqaradi
    except Exception as e:
        print(f"Xato yuz berdi: {e}")


def view(data: list):
    url = "https://api.aistudy.uz/api/StudyAILms/UserWatchStory/CreateOrUpdateLessonWatch"

    headers = {
        "Accept": "application/json, text/plain, */*",
        "Content-Type": "application/json",
        "Authorization": f"Bearer {tokn}",
        "Origin": "https://omp.aistudy.uz",
        "Referer": "https://omp.aistudy.uz/"
    }

    for lesson_id in data:
        payload = {
            "lessonId": lesson_id,
            "language": "uz",
            "percentJson": {
                "uz": "100.00",
                "ru": "100.00",
                "en": "100.00"
            },
            "usedTime": 1000.962666
        }

        try:
            response = requests.post(url, headers=headers, json=payload, timeout=10)
            response.raise_for_status()  # HTTP error bo'lsa Exception tashlaydi
            print(f"ko'rildi!... {lesson_id}")
        except Exception as e:
            print(f"Xato lessonId={lesson_id}: {e}")


def test(quiz_id):
# tokenni oldindan olingan fayldan yoki argumentdan
    url = "https://api.aistudy.uz/api/StudyAILms/Quiz/CheckQuizAndSaveResult"

    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "Authorization": f"Bearer {tokn}"
    }


    # quiz ma'lumotlarini dict ko'rinishida saqlaymiz
    quiz_data = {
        1: {
            "quizId": 1,
            "quizQuestions": [
                {"quizQuestionId": 1, "answers": [{"answerId": 2, "state": True}]},
                {"quizQuestionId": 2, "answers": [{"answerId": 8, "state": True}]},
                {"quizQuestionId": 3, "answers": [{"answerId": 12, "state": True}]},
                {"quizQuestionId": 4, "answers": [{"answerId": 14, "state": True}]},
                {"quizQuestionId": 5, "answers": [{"answerId": 18, "state": True}]},
                {"quizQuestionId": 6, "answers": [{"answerId": 22, "state": True}]}
            ]
        },
        2: {
            "quizId": 2,
            "quizQuestions": [
                {"quizQuestionId": 7, "answers": [{"answerId": 26, "state": True}]},
                {"quizQuestionId": 8, "answers": [{"answerId": 29, "state": True}]},
                {"quizQuestionId": 9, "answers": [{"answerId": 34, "state": True}]},
                {"quizQuestionId": 10, "answers": [{"answerId": 37, "state": True}]},
                {"quizQuestionId": 11, "answers": [{"answerId": 41, "state": True}]},
                {"quizQuestionId": 12, "answers": [{"answerId": 48, "state": True}]}
            ]
        },
        3: {
            "quizId": 3,
            "quizQuestions": [
                {"quizQuestionId": 13, "answers": [{"answerId": 50, "state": True}]},
                {"quizQuestionId": 14, "answers": [{"answerId": 53, "state": True}]},
                {"quizQuestionId": 15, "answers": [{"answerId": 59, "state": True}]},
                {"quizQuestionId": 16, "answers": [{"answerId": 62, "state": True}]},
                {"quizQuestionId": 17, "answers": [{"answerId": 68, "state": True}]},
                {"quizQuestionId": 18, "answers": [{"answerId": 70, "state": True}]},
                {"quizQuestionId": 19, "answers": [{"answerId": 75, "state": True}]}
            ]
        },
        4: {
            "quizId": 4,
            "quizQuestions": [
                {"quizQuestionId": 20, "answers": [{"answerId": 77, "state": True}]},
                {"quizQuestionId": 21, "answers": [{"answerId": 82, "state": True}]},
                {"quizQuestionId": 22, "answers": [{"answerId": 86, "state": True}]},
                {"quizQuestionId": 23, "answers": [{"answerId": 90, "state": True}]},
                {"quizQuestionId": 24, "answers": [{"answerId": 95, "state": True}]},
                {"quizQuestionId": 25, "answers": [{"answerId": 100, "state": True}]},
                {"quizQuestionId": 26, "answers": [{"answerId": 101, "state": True}]}
            ]
        },
        5: {
            "quizId": 5,
            "quizQuestions": [
                {"quizQuestionId": 27, "answers": [{"answerId": 106, "state": True}]},
                {"quizQuestionId": 28, "answers": [{"answerId": 112, "state": True}]},
                {"quizQuestionId": 29, "answers": [{"answerId": 114, "state": True}]},
                {"quizQuestionId": 30, "answers": [{"answerId": 117, "state": True}]},
                {"quizQuestionId": 31, "answers": [{"answerId": 122, "state": True}]},
                {"quizQuestionId": 32, "answers": [{"answerId": 127, "state": True}]},
                {"quizQuestionId": 33, "answers": [{"answerId": 130, "state": True}]},
                {"quizQuestionId": 34, "answers": [{"answerId": 135, "state": True}]},
                {"quizQuestionId": 35, "answers": [{"answerId": 139, "state": True}]},
                {"quizQuestionId": 36, "answers": [{"answerId": 142, "state": True}]},
                {"quizQuestionId": 37, "answers": [{"answerId": 146, "state": True}]},
                {"quizQuestionId": 38, "answers": [{"answerId": 149, "state": True}]}
            ]
        }
    }

    # quiz_id mavjud bo'lsa POST qilamiz
    if quiz_id in quiz_data:
        payload = quiz_data[quiz_id]
        response = requests.post(url, headers=headers, json=payload)
        print(response.json())
    else:
        print("topilmadi!")
