#!/usr/bin/env python3
import os
import subprocess
import datetime
import random
import argparse

def run_command(cmd):
    """执行shell命令"""
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"命令执行失败: {cmd}")
        print(f"错误信息: {result.stderr}")
    return result.returncode == 0

def create_repo_if_not_exists():
    """创建或初始化git仓库"""
    if not os.path.exists('.git'):
        print("初始化git仓库...")
        run_command('git init')

        # 创建README文件
        with open('README.md', 'w', encoding='utf-8') as f:
            f.write('# GitHub Contribution Calendar\n\n这是一个用于生成GitHub贡献日历的项目。\n')

        run_command('git add README.md')
        run_command('git commit -m "Initial commit"')
        print("请手动添加远程仓库: git remote add origin <your-repo-url>")

def make_commits_for_date(date, num_commits=None):
    """为指定日期创建提交"""
    if num_commits is None:
        num_commits = random.randint(1, 10)

    date_str = date.strftime('%Y-%m-%d')

    for i in range(num_commits):
        # 创建或修改文件
        filename = f'contributions/{date_str}.txt'
        os.makedirs('contributions', exist_ok=True)

        with open(filename, 'a', encoding='utf-8') as f:
            f.write(f'Contribution {i+1} on {date_str} at {datetime.datetime.now()}\n')

        # 添加到git
        run_command(f'git add {filename}')

        # 创建提交，设置提交时间
        commit_time = date.strftime('%Y-%m-%d %H:%M:%S')
        commit_msg = f'Contribution {i+1} on {date_str}'

        env = os.environ.copy()
        env['GIT_AUTHOR_DATE'] = commit_time
        env['GIT_COMMITTER_DATE'] = commit_time

        cmd = f'git commit -m "{commit_msg}"'
        subprocess.run(cmd, shell=True, env=env)

    print(f'为 {date_str} 创建了 {num_commits} 个提交')

def fill_calendar(start_date, end_date, intensity='random'):
    """填充指定时间范围的贡献日历"""
    current_date = start_date

    while current_date <= end_date:
        # 跳过周末（可选）
        # if current_date.weekday() >= 5:
        #     current_date += datetime.timedelta(days=1)
        #     continue

        if intensity == 'random':
            # 随机强度，有些天不提交
            if random.random() > 0.3:  # 70%的概率有提交
                num_commits = random.choices([1, 2, 3, 5, 8], weights=[40, 30, 15, 10, 5])[0]
                make_commits_for_date(current_date, num_commits)
        elif intensity == 'light':
            if random.random() > 0.5:  # 50%的概率有提交
                make_commits_for_date(current_date, random.randint(1, 3))
        elif intensity == 'moderate':
            if random.random() > 0.2:  # 80%的概率有提交
                make_commits_for_date(current_date, random.randint(2, 6))
        elif intensity == 'heavy':
            make_commits_for_date(current_date, random.randint(5, 15))

        current_date += datetime.timedelta(days=1)

def main():
    parser = argparse.ArgumentParser(description='生成GitHub贡献日历')
    parser.add_argument('--start', type=str, help='开始日期 (YYYY-MM-DD)',
                       default=(datetime.date.today() - datetime.timedelta(days=365)).strftime('%Y-%m-%d'))
    parser.add_argument('--end', type=str, help='结束日期 (YYYY-MM-DD)',
                       default=datetime.date.today().strftime('%Y-%m-%d'))
    parser.add_argument('--intensity', type=str, choices=['light', 'moderate', 'heavy', 'random'],
                       default='random', help='提交强度')
    parser.add_argument('--push', action='store_true', help='自动推送到远程仓库')

    args = parser.parse_args()

    try:
        start_date = datetime.datetime.strptime(args.start, '%Y-%m-%d').date()
        end_date = datetime.datetime.strptime(args.end, '%Y-%m-%d').date()
    except ValueError:
        print("日期格式错误，请使用 YYYY-MM-DD 格式")
        return

    print(f"开始生成 {start_date} 到 {end_date} 的贡献记录...")
    print(f"强度级别: {args.intensity}")

    # 创建仓库
    create_repo_if_not_exists()

    # 填充日历
    fill_calendar(start_date, end_date, args.intensity)

    print("\n贡献记录生成完成！")

    if args.push:
        print("推送到远程仓库...")
        if run_command('git push origin main'):
            print("推送成功！")
        else:
            print("推送失败，请检查远程仓库配置")
    else:
        print("使用 'git push origin main' 推送到远程仓库")
        print("或者使用 --push 参数自动推送")

if __name__ == '__main__':
    main()