많은 분이 ros2 run 명령어 실행 시 어려움을 겪으시는 것 같아 내용을 정리하여 공유합니다. C++로 작성하신 분들은 큰 문제가 없겠지만, Python으로 노드를 실행할 때 발생하는 문제들을 해결하는 데 도움이 되길 바랍니다.

저 또한 Python 노드 구성이 익숙하지 않아 Gemini와 GPT의 도움을 받아 파일을 수정하였으며, 궁금한 점은 AI 도구를 활용해 보시는 것을 추천합니다.


1. ROS 2 Python 패키지 표준 구조
   
<img width="1224" height="328" alt="image" src="https://github.com/user-attachments/assets/ca490a8b-ed9f-4991-84e5-848cd55ede73" />

   
지금 보고 계신 구조가 ROS 2 Python 패키지의 전형적인 모습입니다.

    resource/: 패키지 이름과 동일한 빈 파일이 위치해야 합니다 

    wall_follow/: 실제 Python 소스 코드(.py)가 들어가는 공간입니다 (wall_follow_node.py)

    CMakeLists.txt: Python 전용 패키지에서는 필요하지 않으므로 제거해 주세요.

2. 주요 수정 사항

    파일 위치: 소스 코드를 scripts/가 아닌 내부 wall_follow/ 폴더에 배치하세요.

    package.xml: <build_type>을 ament_cmake에서 ament_python으로 변경하세요.

    setup.cfg: 경로 설정(script_dir, install_scripts)을 패키지 이름인 **wall_follow**로 일치시켜야 합니다.

    setup.py: entry_points 내 실행 파일 경로에서 .py 확장자를 제거하고 등록해야 합니다.

이 외의 수정부분들은 올려진 파일을 참고하면 좋을 것 같습니다.

4. 테스트 완료 (2026/01/27)

위 설정을 적용하여 정상 작동을 확인하였습니다.

    주의사항: 현재 예시의 wall_follow_node.py는 이찬우 학생의 코드입니다. 그대로 실행하지 마시고, 반드시 본인의 코드로 수정한 뒤 돌리시기 바랍니다!
  
