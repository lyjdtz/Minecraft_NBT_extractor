#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Minecraft NBT文件提取器 (使用nbtlib)
用于解析和导出Minecraft的NBT格式数据文件
"""

import os
import json
import argparse
from datetime import datetime
import sys

def extract_nbt_file(file_path):
    """
    解析NBT文件并导出数据
    
    Args:
        file_path: NBT文件路径
    
    Returns:
        dict: 解析后的数据
    """
    try:
        # 动态导入nbtlib以避免依赖问题
        import nbtlib
        from nbtlib.tag import Compound
        
        print(f"尝试使用nbtlib解析: {file_path}")
        
        # 使用nbtlib读取文件
        nbt_file = nbtlib.load(file_path)
        
        # 转换为Python字典
        if isinstance(nbt_file, Compound):
            data = convert_nbt_to_dict(nbt_file)
            return data
        else:
            print(f"警告: 文件格式不是预期的Compound类型: {type(nbt_file)}")
            return convert_nbt_to_dict(nbt_file)
            
    except Exception as e:
        print(f"错误: 使用nbtlib解析失败: {str(e)}")
        
        # 尝试备用方法 - 手动处理gzip压缩
        try:
            import gzip
            with open(file_path, 'rb') as f:
                try:
                    # 尝试直接用gzip解压
                    f.seek(0)
                    decompressed = gzip.decompress(f.read())
                    print(f"成功解压gzip数据，大小: {len(decompressed)} 字节")
                    
                    # 尝试使用nbtlib解析解压后的数据
                    import io
                    from nbtlib import parse_nbt
                    nbt_data = parse_nbt(decompressed)
                    return convert_nbt_to_dict(nbt_data)
                    
                except Exception as e2:
                    print(f"解压后解析失败: {str(e2)}")
                    return {
                        "error": str(e),
                        "fallback": {
                            "decompressed_size": len(decompressed),
                            "note": "文件可能是gzip压缩的，但需要更复杂的解析"
                        }
                    }
        except Exception as e3:
            print(f"备用方法也失败: {str(e3)}")
            return {"error": str(e), "note": "无法解析此NBT文件"}

def convert_nbt_to_dict(nbt_obj):
    """
    递归将nbtlib对象转换为Python字典
    """
    import nbtlib
    from nbtlib.tag import Compound, List, Byte, Short, Int, Long, Float, Double, String, \
                           ByteArray, IntArray, LongArray
    
    if isinstance(nbt_obj, Compound):
        result = {}
        for key, value in dict(nbt_obj).items():
            result[key] = convert_nbt_to_dict(value)
        return result
    elif isinstance(nbt_obj, List):
        return [convert_nbt_to_dict(item) for item in nbt_obj]
    elif isinstance(nbt_obj, (Byte, Short, Int, Long, Float, Double)):
        return int(nbt_obj) if isinstance(nbt_obj, (Byte, Short, Int, Long)) else float(nbt_obj)
    elif isinstance(nbt_obj, String):
        return str(nbt_obj)
    elif isinstance(nbt_obj, (ByteArray, IntArray, LongArray)):
        return list(nbt_obj)
    else:
        # 处理其他可能的类型
        try:
            return str(nbt_obj)
        except:
            return f"<未知类型: {type(nbt_obj)}>"

def save_to_file(data, output_path, output_format='json'):
    """
    保存数据到文件
    """
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            if output_format == 'json':
                # 确保JSON可序列化
                def make_json_serializable(obj):
                    # 检查是否为字典类型
                    if isinstance(obj, dict):
                        return {key: make_json_serializable(value) for key, value in obj.items()}
                    # 检查是否为列表类型
                    elif isinstance(obj, list):
                        return [make_json_serializable(item) for item in obj]
                    # 基本类型直接返回
                    elif isinstance(obj, (int, float, str, bool, type(None))):
                        return obj
                    # 其他类型转换为字符串
                    else:
                        return str(obj)
                
                serializable_data = make_json_serializable(data)
                json.dump(serializable_data, f, ensure_ascii=False, indent=2)
            else:
                # 文本格式输出
                f.write(format_data_text(data))
        print(f"数据已保存到: {output_path}")
    except Exception as e:
        print(f"错误: 无法保存到文件 {output_path}: {str(e)}")

def format_data_text(data, indent=0):
    """
    将数据格式化为文本形式
    """
    result = []
    if isinstance(data, dict):
        for key, value in data.items():
            result.append(' ' * indent + f"{key}:")
            result.append(format_data_text(value, indent + 2))
    elif isinstance(data, list):
        for index, item in enumerate(data):
            result.append(' ' * indent + f"[{index}]:")
            result.append(format_data_text(item, indent + 2))
    else:
        result.append(' ' * indent + str(data))
    return '\n'.join(result)

def batch_process_directory(directory, output_format='json'):
    """
    批量处理目录中的所有.dat文件
    """
    # 创建输出目录
    output_dir = os.path.join(directory, f"nbt_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}")
    os.makedirs(output_dir, exist_ok=True)
    
    # 获取所有.dat文件
    dat_files = [f for f in os.listdir(directory) if f.endswith('.dat')]
    
    if not dat_files:
        print("未找到.dat文件")
        return
    
    print(f"找到 {len(dat_files)} 个.dat文件")
    
    success_count = 0
    for dat_file in dat_files:
        file_path = os.path.join(directory, dat_file)
        print(f"\n处理文件: {dat_file}")
        
        data = extract_nbt_file(file_path)
        if data:
            output_filename = f"{os.path.splitext(dat_file)[0]}.{output_format}"
            output_path = os.path.join(output_dir, output_filename)
            save_to_file(data, output_path, output_format)
            success_count += 1
        else:
            print(f"跳过文件: {dat_file}")
    
    print(f"\n处理完成! 成功解析 {success_count}/{len(dat_files)} 个文件")
    print(f"导出目录: {output_dir}")

def main():
    """
    主函数
    """
    parser = argparse.ArgumentParser(description='Minecraft NBT文件提取器 (使用nbtlib)')
    
    # 创建互斥组以选择单个文件或目录模式
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('-f', '--file', help='指定单个.dat文件路径')
    group.add_argument('-d', '--dir', help='指定目录，批量处理所有.dat文件', default='.')
    
    parser.add_argument('-o', '--output', help='输出文件路径（仅单个文件模式有效）')
    parser.add_argument('-fmt', '--format', help='输出格式 (json/text)', default='json', choices=['json', 'text'])
    
    args = parser.parse_args()
    
    print("===== Minecraft NBT文件提取器 (使用nbtlib) =====")
    print("用于解析和导出Minecraft的NBT格式数据文件")
    print()
    
    # 单个文件模式
    if args.file:
        file_path = args.file
        if not os.path.exists(file_path):
            print(f"错误: 文件不存在: {file_path}")
            sys.exit(1)
        
        # 解析文件
        data = extract_nbt_file(file_path)
        if data:
            # 确定输出路径
            if args.output:
                output_path = args.output
            else:
                base_name = os.path.splitext(file_path)[0]
                output_path = f"{base_name}.{args.format}"
            
            # 保存数据
            save_to_file(data, output_path, args.format)
    
    # 目录批量处理模式
    else:
        directory = args.dir
        if not os.path.isdir(directory):
            print(f"错误: 目录不存在: {directory}")
            sys.exit(1)
        
        batch_process_directory(directory, args.format)

if __name__ == '__main__':
    main()