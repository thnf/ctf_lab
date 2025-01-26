#!/bin/env python3

import os
import sys

def process_dockfile_template(template_path: str, output_path: str):
    STATE_NOT_MODULE = 0
    STATE_MODULE = 1

    with open(output_path, 'w') as output_file:
        with open(template_path, 'r') as template_file:
            state = STATE_NOT_MODULE
            modules = []
            for line in template_file:
                if line.startswith('MODULE '):
                    if state == STATE_NOT_MODULE:
                        state = STATE_MODULE
                    if state == STATE_MODULE:
                        module_name = line[7:-1].strip()
                        modules.append(module_name)
                else:
                    if state == STATE_MODULE:
                        state = STATE_NOT_MODULE
                        output_file.write(renderModules(modules))
                        modules = []
                    output_file.write(line)
            if state == STATE_MODULE and len(modules) > 0:
                output_file.write(renderModules(modules))

def renderModules(modules: list[str]):
    pre_run_dockerfile_contents = []
    post_run_dockerfile_contents = []
    run_cmds = []
    for module in modules:
        dir_path = f'modules/{module}'
        assert os.path.isdir(dir_path), '{dir_path} not found!'

        # pre_run.Dockerfile
        pre_run_dockerfile_path = f'{dir_path}/pre_run.Dockerfile'
        if os.path.exists(pre_run_dockerfile_path):
            with open(pre_run_dockerfile_path, 'r') as f:
                pre_run_dockerfile_contents.append(f.read())

        # build.sh
        build_sh_path = f'{dir_path}/build.sh'
        if os.path.exists(build_sh_path):
            run_cmds.append(f'source /tmp/modules/{module}/build.sh')

        # share dir
        share_dir = f'/usr/local/share/modules/{module}'
        run_cmds.append(f'mkdir -p {share_dir}')

        # scripts
        scripts = ['pre_flag.sh', 'post_flag.sh', 'run.sh']
        for script in scripts:
            script_path = f'{dir_path}/{script}'
            if os.path.exists(script_path):
                run_cmds.append(f'mv /tmp/modules/{module}/{script} {share_dir}')

        # post_run.Dockerfile
        post_run_dockerfile_path = f'{dir_path}/post_run.Dockerfile'
        if os.path.exists(post_run_dockerfile_path):
            with open(post_run_dockerfile_path, 'r') as f:
                post_run_dockerfile_contents.append(f.read())
    run_cmds.append('rm -rf /tmp/modules')
    copy_module_dirs_str = '\n'.join([f'COPY modules/{d} /tmp/modules/{d}/' for d in modules])
    pre_run_dockerfile_contents_str = '\n'.join(pre_run_dockerfile_contents)
    run_cmds_str = ' && \\\n    '.join(run_cmds)
    post_run_dockerfile_contents_str = '\n'.join(post_run_dockerfile_contents)
    return f'{pre_run_dockerfile_contents_str}\n{copy_module_dirs_str}\nRUN {run_cmds_str}\n{post_run_dockerfile_contents_str}'

if __name__ == '__main__':
    dir_path = sys.argv[1]
    process_dockfile_template(os.path.join(dir_path, "Dockerfile.template"),
                              os.path.join(dir_path, 'Dockerfile'))
