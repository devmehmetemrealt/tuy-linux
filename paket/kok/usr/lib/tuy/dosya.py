"""Heybe'nin dosya işlemleri (arayüzden bağımsız)."""
import os
import shutil

def unique_path(folder, name):
    """Var olan bir dosyanın üzerine asla yazma."""
    target, n = os.path.join(folder, name), 1
    stem, ext = os.path.splitext(name)
    while os.path.lexists(target):
        target = os.path.join(folder, f"{stem} ({n}){ext}")
        n += 1
    return target

def transfer(source, folder, move=False):
    real_source, real_folder = os.path.realpath(source), os.path.realpath(folder)
    if os.path.isdir(source) and not os.path.islink(source):
        if os.path.commonpath([real_source, real_folder]) == real_source:
            raise ValueError("Klasör kendi içine kopyalanamaz")
    if move and os.path.dirname(os.path.abspath(source)) == os.path.abspath(folder):
        return source
    target = unique_path(folder, os.path.basename(source))
    if move:
        shutil.move(source, target)
    elif os.path.islink(source):
        os.symlink(os.readlink(source), target)
    elif os.path.isdir(source):
        shutil.copytree(source, target, symlinks=True)
    else:
        shutil.copy2(source, target)
    return target
