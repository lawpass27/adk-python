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

import asyncio

import agent
from dotenv import load_dotenv
from google.adk.cli.utils import logs
from google.adk.runners import InMemoryRunner
from google.adk.sessions import Session
from google.genai import types

load_dotenv(override=True)
logs.log_to_tmp_folder()


async def main():
  app_name = 'simple_chatbot_app'
  user_id = 'user1'

  runner = InMemoryRunner(
      agent=agent.root_agent,
      app_name=app_name,
  )

  session = await runner.session_service.create_session(
      app_name=app_name, user_id=user_id
  )

  async def run_prompt(new_message: str):
    content = types.Content(
        role='user', parts=[types.Part.from_text(text=new_message)]
    )
    print(f'\n사용자: {new_message}')
    print('-' * 50)

    async for event in runner.run_async(
        user_id=user_id,
        session_id=session.id,
        new_message=content,
    ):
      if event.content.parts and event.content.parts[0].text:
        print(f'챗봇: {event.content.parts[0].text}')

  # 대화 예제
  print('=' * 50)
  print('간단한 대화 챗봇 시작!')
  print('=' * 50)

  await run_prompt('안녕하세요!')
  await run_prompt('지금 몇 시예요?')
  await run_prompt('농담 하나 해주세요')
  await run_prompt('25 곱하기 4는 얼마예요?')
  await run_prompt('재미있는 사실 하나 알려주세요')
  await run_prompt('고마워요!')

  print('\n' + '=' * 50)
  print('대화 종료')
  print('=' * 50)


if __name__ == '__main__':
  asyncio.run(main())
