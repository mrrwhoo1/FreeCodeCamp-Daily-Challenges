"""
Photo Storage

Given a photo size in megabytes (MB), and hard drive capacity in gigabytes (GB), return the number of photos the hard drive can store using the following constraints:

    1 gigabyte equals 1000 megabytes.
    Return the number of whole photos the drive can store.


"""


def number_of_photos(photo_size_mb, drive_size_gb):

    photo = 1000000
    drive = 1000000000

    photo_size = photo * photo_size_mb
    drive_size = drive * drive_size_gb

    final = drive_size / photo_size
    return int(final)
