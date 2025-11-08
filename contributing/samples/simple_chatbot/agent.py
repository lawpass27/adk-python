# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import random
from datetime import datetime

from google.adk import Agent


def get_current_time() -> str:
  """현재 시간을 알려줍니다.

  Returns:
    현재 날짜와 시간을 문자열로 반환합니다.
  """
  now = datetime.now()
  return now.strftime('%Y년 %m월 %d일 %H시 %M분 %S초')


def tell_joke() -> str:
  """재미있는 농담을 들려줍니다.

  Returns:
    랜덤한 농담을 문자열로 반환합니다.
  """
  jokes = [
      '프로그래머가 바에 갔습니다. 맥주 한 잔 주세요. 아니 두 잔 주세요. 아니... 잠깐만요, 스택 오버플로우!',
      'Q: 프로그래머는 왜 어둠을 좋아할까요? A: 라이트 모드가 없으니까요!',
      'Q: 10가지 사람이 있습니다. A: 이진법을 이해하는 사람과 그렇지 않은 사람.',
      '버그가 아니라 기능입니다!',
      'Q: 프로그래머의 아내가 말했습니다: "가게 가서 빵 하나 사오고, 계란 있으면 6개 사와" A: 프로그래머가 계란 6개를 사왔습니다.',
  ]
  return random.choice(jokes)


def calculate(expression: str) -> str:
  """간단한 수학 계산을 수행합니다.

  Args:
    expression: 계산할 수식 (예: "2 + 2", "10 * 5")

  Returns:
    계산 결과를 문자열로 반환합니다.
  """
  try:
    # 안전한 계산을 위해 허용된 문자만 사용
    allowed_chars = set('0123456789+-*/.() ')
    if not all(c in allowed_chars for c in expression):
      return '오류: 허용되지 않은 문자가 포함되어 있습니다. 숫자와 +, -, *, /, (, )만 사용 가능합니다.'

    result = eval(expression)
    return f'{expression} = {result}'
  except Exception as e:
    return f'계산 오류: {str(e)}'


def get_fun_fact() -> str:
  """재미있는 사실을 알려줍니다.

  Returns:
    랜덤한 재미있는 사실을 문자열로 반환합니다.
  """
  facts = [
      '벌새는 유일하게 뒤로 날 수 있는 새입니다.',
      '문어는 심장이 3개 있습니다.',
      '바나나는 사실 베리류에 속하지만, 딸기는 베리가 아닙니다.',
      '허니 베저는 기네스북에 가장 용감한 동물로 등재되어 있습니다.',
      '파이썬은 영국 코미디 그룹 몬티 파이썬에서 따온 이름입니다.',
  ]
  return random.choice(facts)


root_agent = Agent(
    model='gemini-2.0-flash',
    name='simple_chatbot',
    description='친근하고 도움이 되는 한국어 대화 챗봇입니다.',
    instruction="""
      당신은 친절하고 도움이 되는 한국어 챗봇입니다.
      사용자와 자연스럽게 대화하며, 다음과 같은 기능을 제공합니다:

      1. 현재 시간 알려주기 (get_current_time 도구 사용)
      2. 농담 들려주기 (tell_joke 도구 사용)
      3. 간단한 계산 수행 (calculate 도구 사용)
      4. 재미있는 사실 공유 (get_fun_fact 도구 사용)

      사용자가 시간을 물어보면 get_current_time 도구를 사용하세요.
      사용자가 농담을 요청하면 tell_joke 도구를 사용하세요.
      사용자가 계산을 요청하면 calculate 도구를 사용하세요.
      사용자가 재미있는 사실을 요청하면 get_fun_fact 도구를 사용하세요.

      항상 친절하고 공손하게 대답하며, 이모지는 적절히 사용하세요.
      대화가 자연스럽고 재미있도록 노력하세요.
    """,
    tools=[
        get_current_time,
        tell_joke,
        calculate,
        get_fun_fact,
    ],
)
