import os
from multiprocessing import Pool

def GetCommand(command, den, tag):
  return command%(den,tag)

def ex(command):
  print('Executing command: ', command)
  os.system(command)

def RunTnP(listOfArguments):
  den, tag = listOfArguments 
  for c in commands: ex(GetCommand(c, den, tag))
  return True

den = ['promptMVA'] 
num = ['passtight']

listInput = []
for d in den:
  for n in num:
    listInput.append([d,n])
njobs = len(listInput)
print('List of inputs (%i):\n'%njobs, listInput)

commands = [
 'python3 tnpEGM_fitter.py etc/config/settings_ele_%s_2024_as_EGM.py --flag %s --createBins',
 'python3 tnpEGM_fitter.py etc/config/settings_ele_%s_2024_as_EGM.py --flag %s --createHists',
 'python3 tnpEGM_fitter.py etc/config/settings_ele_%s_2024_as_EGM.py --flag %s --doFit',
 'python3 tnpEGM_fitter.py etc/config/settings_ele_%s_2024_as_EGM.py --flag %s --doFit --mcSig --altSig',
 'python3 tnpEGM_fitter.py etc/config/settings_ele_%s_2024_as_EGM.py --flag %s --doFit --altSig',
 'python3 tnpEGM_fitter.py etc/config/settings_ele_%s_2024_as_EGM.py --flag %s --doFit --altBkg',
 'python3 tnpEGM_fitter.py etc/config/settings_ele_%s_2024_as_EGM.py --flag %s --sumUp'
]
if njobs == 1:
  print('Secuential mode...')
  RunTnP(listInput[0])
else: 
  print('Multiprocess: calculating %i scale factors...'%njobs)
  pool = Pool(njobs)
  retlist = pool.map(RunTnP, listInput)
  pool.close()
  pool.join()

#os.system("mv results results_data2017_MPID")
