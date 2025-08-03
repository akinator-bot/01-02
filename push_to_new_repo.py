#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
推送项目到新仓库的自动重试脚本
解决网络连接不稳定问题
"""

import subprocess
import time
import sys

def run_git_command(command, max_retries=5, delay=10):
    """
    执行git命令，支持自动重试
    """
    for attempt in range(max_retries):
        try:
            print(f"\n🔄 尝试第 {attempt + 1} 次: {command}")
            result = subprocess.run(
                command.split(),
                capture_output=True,
                text=True,
                timeout=120  # 2分钟超时
            )
            
            if result.returncode == 0:
                print(f"✅ 成功: {command}")
                print(result.stdout)
                return True
            else:
                print(f"❌ 失败 (尝试 {attempt + 1}/{max_retries}): {result.stderr}")
                if attempt < max_retries - 1:
                    print(f"⏳ 等待 {delay} 秒后重试...")
                    time.sleep(delay)
                    
        except subprocess.TimeoutExpired:
            print(f"⏰ 超时 (尝试 {attempt + 1}/{max_retries})")
            if attempt < max_retries - 1:
                print(f"⏳ 等待 {delay} 秒后重试...")
                time.sleep(delay)
        except Exception as e:
            print(f"💥 异常 (尝试 {attempt + 1}/{max_retries}): {e}")
            if attempt < max_retries - 1:
                print(f"⏳ 等待 {delay} 秒后重试...")
                time.sleep(delay)
    
    return False

def main():
    print("🚀 开始推送项目到新仓库: akinator-bot/01-02")
    print("=" * 60)
    
    # 检查远程仓库配置
    print("\n📋 检查远程仓库配置...")
    result = subprocess.run(["git", "remote", "-v"], capture_output=True, text=True)
    print(result.stdout)
    
    # 检查当前状态
    print("\n📊 检查当前git状态...")
    result = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True)
    if result.stdout.strip():
        print("⚠️ 发现未提交的更改:")
        print(result.stdout)
        print("\n📝 提交所有更改...")
        subprocess.run(["git", "add", "."])
        subprocess.run(["git", "commit", "-m", "Update before pushing to new repo"])
    else:
        print("✅ 工作目录干净")
    
    # 推送到新仓库
    print("\n🔄 开始推送到新仓库...")
    success = run_git_command("git push origin-02 main", max_retries=10, delay=15)
    
    if success:
        print("\n🎉 成功推送到新仓库!")
        print("📍 新仓库地址: https://github.com/akinator-bot/01-02")
        print("🔗 Actions页面: https://github.com/akinator-bot/01-02/actions")
        
        # 检查新仓库的构建状态
        print("\n⏳ 等待30秒后检查构建状态...")
        time.sleep(30)
        
        # 这里可以添加检查新仓库构建状态的代码
        print("\n📋 请手动检查新仓库的GitHub Actions构建状态")
        print("🔗 https://github.com/akinator-bot/01-02/actions")
        
    else:
        print("\n❌ 推送失败，请尝试以下备选方案:")
        print("\n🔧 备选方案:")
        print("1. 手动上传: 将项目文件夹压缩后通过GitHub网页界面上传")
        print("2. 使用SSH: 配置SSH密钥后使用SSH协议推送")
        print("3. 使用代理: 配置网络代理后重试")
        print("4. 稍后重试: 等待网络恢复后重新运行此脚本")
        
        print("\n📦 创建压缩包用于手动上传...")
        try:
            import zipfile
            import os
            
            zip_filename = "stock-app-for-01-02.zip"
            with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
                for root, dirs, files in os.walk("."):
                    # 排除.git目录和其他不需要的文件
                    dirs[:] = [d for d in dirs if not d.startswith('.git')]
                    for file in files:
                        if not file.startswith('.git') and not file.endswith('.zip'):
                            file_path = os.path.join(root, file)
                            arcname = os.path.relpath(file_path, ".")
                            zipf.write(file_path, arcname)
            
            print(f"✅ 压缩包已创建: {zip_filename}")
            print("📤 请手动上传到 https://github.com/akinator-bot/01-02")
            
        except Exception as e:
            print(f"❌ 创建压缩包失败: {e}")
    
    print("\n" + "=" * 60)
    print("🏁 脚本执行完成")

if __name__ == "__main__":
    main()