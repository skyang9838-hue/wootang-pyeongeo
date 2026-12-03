# 에이전트용: 과목 몇 개만 검사 (build.py 검사와 같음, 파일은 쓰지 않음)
import os, runpy, sys
sys.argv = [os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build.py')] + sys.argv[1:]
runpy.run_path(sys.argv[0], run_name='__main__')
