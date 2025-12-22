import serial
import time
import os
import re
import sys


def setup_connection(port, baudrate, timeout):
    con = True
    set_con = None
    try:
        set_con = serial.Serial(port=port , baudrate=baudrate , timeout=timeout)
        time.sleep(2)
        con = True
    except Exception as e:
        error_message = 'It is connection error!! Detail: ' + str(e)
        print(error_message)
        con = False

    if con == True:
        print('The connection was successfully!!!')
        return set_con
    elif con == False:
        print('The connection failed.')
        return None


def wait_prompt(set_con, wait_prompt, timeout):
    start_time = time.time()
    full_output = []
    output_log = ''
    prompt_found = False
    while time.time() - start_time < timeout:
        time.sleep(1)
        output = set_con.read_all()

        if len(output) > 0:
            now_output = output.decode('ascii', errors='ignore')
            full_output.append(now_output)
            #print(full_output)
            output_log = ''.join(full_output)
            #print(output_log)
        
            for p in wait_prompt:
                if p in output_log:
                    prompt_found = True
                    break
            if prompt_found == True:
                print('The prompt was found!!')
                break
            else:
                print('The prompt is still searching!!')
    
    if prompt_found == False:
        print('Time out, something is wrong!!')
    ansi_escape_pattern = r'\x1b\[[0-9;?]*[a-zA-Z]'
    output_log = re.sub(ansi_escape_pattern, '', output_log)
    return output_log

    start_time = time.time()
    full_output = []
    output_log = ''
    prompt_found = False
    while time.time() - start_time < timeout:
        time.sleep(1)
        output = set_con.read_all()

        if len(output) > 0:
            now_output = output.decode('ascii', errors='ignore')
            full_output.append(now_output)
            #print(full_output)
            output_log = ''.join(full_output)
            #print(output_log)
        
            for p in wait_prompt:
                if p in output_log:
                    prompt_found = True
                    break
            if prompt_found == True:
                print('The prompt was found!!')
                break
            else:
                print('The prompt is still searching!!')
    
    if prompt_found == False:
        print('Time out, something is wrong!!')
    ansi_escape_pattern = r'\x1b\[[0-9;?]*[a-zA-Z]'
    output_log = re.sub(ansi_escape_pattern, '', output_log)
    return output_log


def boot_log(set_con, prompt_list=['User Name:'], timeout = 600):
    set_con.reset_input_buffer()
    result = wait_prompt(set_con, prompt_list, timeout)
    ansi_escape_pattern = r'\x1b\[[0-9;?]*[a-zA-Z]'
    output_boot = re.sub(ansi_escape_pattern, '', result)
    return output_boot


def send_user(set_con, user, passowrd, prompt_list=[':','#','>'], timeout = 30):
    total_log = ''
    command_1 = '\n'.encode('ascii')
    command_2 = '\n'.encode('ascii')
    command_3 = (user + '\n').encode('ascii')
    command_4 = (passowrd + '\n').encode('ascii')
    set_con.reset_input_buffer()
    set_con.write(command_1)
    result = wait_prompt(set_con, prompt_list, timeout)
    total_log = total_log + result
    set_con.write(command_2)
    result = wait_prompt(set_con, prompt_list, timeout)
    total_log = total_log + result
    set_con.write(command_3)
    result = wait_prompt(set_con, prompt_list, timeout)
    total_log = total_log + result
    set_con.write(command_4)
    result = wait_prompt(set_con, prompt_list, timeout)
    total_log = total_log + result
    
    ansi_escape_pattern = r'\x1b\[[0-9;?]*[a-zA-Z]'
    output_user_pw = re.sub(ansi_escape_pattern, '', total_log)
    return output_user_pw


def send_command(set_con, command, prompt_list=['#', '>'], timeout = 30):
    total_log = ''
    command_1 = '\n'.encode('ascii')
    command_2 = '\n'.encode('ascii')
    command_3 = (command + '\n').encode('ascii')
    set_con.reset_input_buffer()
    set_con.write(command_1)
    result = wait_prompt(set_con, prompt_list, timeout)
    total_log = total_log + result
    set_con.write(command_2)
    result = wait_prompt(set_con, prompt_list, timeout)
    total_log = total_log + result
    set_con.write(command_3)
    result = wait_prompt(set_con, prompt_list, timeout)
    total_log = total_log + result

    ansi_escape_pattern = r'\x1b\[[0-9;?]*[a-zA-Z]'
    final_string = re.sub(ansi_escape_pattern, '', total_log)
    return final_string


def write_file_boot(filename, output_boot_log):
    with open(filename, 'a', encoding = 'utf-8-sig')as f:
        f.write(output_boot_log)


def write_file_user_pw(filename, output_user_pw_log):
    with open(filename, 'a', encoding = 'utf-8-sig')as f:
        f.write(output_user_pw_log)


def write_file(filename, final_string):
    with open(filename, 'a', encoding = 'utf-8-sig')as f:
        f.write(final_string)


def write_file_version(filename, version_info):
    with open(filename, 'a', encoding = 'utf-8-sig')as f:
        f.write('\n')
        f.write('\n')
        f.write('===============================================' + '\n')
        f.write('===============================================' + '\n')
        for line in version_info:
            f.write((line) + '\n')
        f.write('\n')
        f.write('===============================================' + '\n')
        f.write('===============================================' + '\n')


def version_analysis(final_string):
    version_info = []
    version_flag = False
    line_list = final_string.splitlines()
    for line in line_list:
        d = line.strip()
        if len(d) == 0:
            continue
        if 'Version: 3.2.0.32' in line:
            print(d + ' version is right!!')
            version_info.append(d + ' version is right!!')
            version_flag = True
            break
    if version_flag == False:
        print('version is wrong!!')
        version_info.append('version is wrong!!')
    return version_info


def interface_analysis(final_string):
    line_list = []
    port_list = []
    portstatus = []
    result = []
    line_list = final_string.splitlines()
    for line in line_list:
        d = line.strip()
        d_list = d.split()
        if len(d_list) == 0:
            continue
        port_list.append(d_list)
    print(port_list)
    for port in port_list:
        print(len(port))
        if len(port) != 9:
            continue
        portstatus.append(port)
    print(portstatus)
    print(len(portstatus))
    print(portstatus[2:54])
    all_pass_flag = True
    for p in portstatus[2:54]:
        interface_name = p[0]
        status = p[6]
        if 'Down' in p:
            continue
        else:
            all_pass_flag = False
            result.append(interface_name + ' is link Up!!')
            print(interface_name + ' is link up!!')
    if all_pass_flag == True:
        result.append('All Ports are link Down')
        print('All Ports are link Down!!')
        return result
    else:
        return result
    

def write_file_interface(filename, result):
    with open(filename, 'a', encoding = 'utf-8-sig')as f:
        f.write('\n')
        f.write('\n')
        f.write('===============================================' + '\n')
        f.write('===============================================' + '\n')
        for line in result:
            f.write((line) + '\n')
        f.write('\n')
        f.write('===============================================' + '\n')
        f.write('===============================================' + '\n')


def reload(set_con, command, prompt_list=['User Name:','#','>'], timeout = 300):
    total_log = ''
    command_1 = '\n'.encode('ascii')
    command_2 = '\n'.encode('ascii')
    command_3 = (command + '\n').encode('ascii')
    command_4 = ('Y' + '\n').encode('ascii')
    set_con.reset_input_buffer()
    set_con.write(command_1)
    result = wait_prompt(set_con, prompt_list, timeout)
    total_log = total_log + result
    set_con.write(command_2)
    result = wait_prompt(set_con, prompt_list, timeout)
    total_log = total_log + result
    set_con.write(command_3)
    result = wait_prompt(set_con, prompt_list, timeout)
    total_log = total_log + result
    set_con.write(command_4)
    result = wait_prompt(set_con, prompt_list, timeout)
    total_log = total_log + result

    ansi_escape_pattern = r'\x1b\[[0-9;?]*[a-zA-Z]'
    output_reload = re.sub(ansi_escape_pattern, '', total_log)
    return output_reload


def write_file_reload(filename, output_realod_log):
    with open(filename, 'a', encoding = 'utf-8-sig')as f:
        f.write(output_realod_log)


def main():
    PROJECT_DIT = '/home/shikai/Desktop/cisco_project/venv1103'
    os.chdir(PROJECT_DIT)
    set_con = setup_connection('/dev/ttyUSB0', 115200, 5)
    print(set_con)
    # output_boot_log = boot_log(set_con)
    # print(output_boot_log)
    # write_file_boot('cisco_test.txt', output_boot_log)
    # output_user_pw_log = send_user(set_con, 'pega_user', 'Kaikai#8436')
    # print(output_user_pw_log)
    # write_file_user_pw('cisco_test.txt', output_user_pw_log)
    start_time = int(time.time())
    print('Start time is:' + str(start_time))
    duration = 30
    end_time = start_time
    count = 0
    while (end_time - start_time) <= duration:
        count = count + 1
        print('##################  Round  ' + str(count) + '  ########################')
        # output_user_pw_log = send_user(set_con, 'pega_user', 'Kaikai#8436')
        # print(output_user_pw_log)
        # write_file_user_pw('cisco_test.txt', output_user_pw_log)
        time.sleep(1)
        final_string = send_command(set_con, 'terminal datadump')
        print(final_string)
        final_string = send_command(set_con, 'show version')
        print(final_string)
        write_file('cisco_test.txt', final_string)
        version_info= version_analysis(final_string)
        print(version_info)
        write_file_version('cisco_test.txt', version_info)
        final_string = send_command(set_con, 'show interface status')
        print(final_string)
        write_file('cisco_test.txt', final_string)
        interface_result = interface_analysis(final_string)
        write_file_interface('cisco_test.txt', interface_result)
        # output_realod_log = reload(set_con, 'reload')
        # print(output_realod_log)
        # write_file_reload('cisco_test.txt', output_realod_log)
        end_time = int(time.time())
        print('End_time is :' + str(end_time))




main()