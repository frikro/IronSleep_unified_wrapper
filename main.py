"""This function is a wrapper for the IronSleep processing pipeline."""
import yaml
import os
import glob
##0. create a mini map of the data
def map_data(settings):

    pass
    #we want to create a pandas table with the subject structure
    """
    | Subject | Sessions | file directories |
    |---------|----------|----------------- |
    |         |          |                  |
    |         |          |                  |
    """
    #loop through the subjects and sessions:
    file_structure=settings['dataset_structure']['raw_structure'].split('/')#we could also have rogue files
    depth=len(file_structure)
    pattern='/'.join(["*"]*depth)
    root_dir=settings['dataset_structure']['root_directory']
    sub_data=[]

    all_files=glob.glob()
    # to do: add an option to have placeholders for ignored directories
    if session in file_structure:
        if file_structure.index('subject')>file_structure.index('session'):#we have subjects within sessions
            sessions=os.listdir(root_dir)
            for session in sessions:
                subjects=os.listdir(root_dir+session)
                for subject in subjects: #we now need to populate the data structure
                    pass
        else:#we have sessions within subjects
            subjects=os.listdir(root_dir)
            for subject in subjects:
                sessions=os.listdir(root_dir+session)
                for session in sessions: #we now need to populate the data structure
                    pass
    subs=os.listdir(root_dir)
    for sub in subs:
        sessions=os.listdir(root_dir+sub)
# if the subjects come before the sessions, we want to loop sessions in subjects, if they come after the sessions, we want to loop subjects in sessions and if we don't have sessions, we create 'session 1'

   
        
##1. DICOM to nifti conversion
def conversion_wrapper(settings):
    pass
##2. LORAKS reconstruction of MRI raw data
def LORAKS_wrapper(settings):
    pass
##3. bisification
def bidsification_wrapper(settings):
    pass
##4. denoising
def denoising_wrapper(settings):
    pass



def main():
    ##preparing steps
    with open('global_settings.yaml','r') as f:
        settings=yaml.safe_load(f)

    map_data(settings)
    conversion_wrapper(settings)
    LORAKS_wrapper(settings)
    bidsification_wrapper(settings)    
    denoising_wrapper()


main()