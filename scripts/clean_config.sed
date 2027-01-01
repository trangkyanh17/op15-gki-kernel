/^# KernelSU$/,/^# end of KernelSU$/d
/^# Baseband Security Guard Configuration$/,/^# end of Baseband Security Guard Configuration$/d
/^#.*[Kk]ernel[Ss][Uu]/d
/^#.*[Ss][Uu][Ss][Ff][Ss]/d
/^#.*[Ss]imonpunk/d
/^#.*[Bb]aka[Ss][Uu]/d
/^#.*[Bb]aseband/d
/^#\{0,1\} *CONFIG_KSU/d
/^#\{0,1\} *CONFIG_BBG/d
/^#\{0,1\} *CONFIG_TCP_CONG_BBR3/d
/^#\{0,1\} *CONFIG_DEFAULT_BBR3/d
/^#\{0,1\} *CONFIG_MQ_IOSCHED_ADIOS/d
/^#\{0,1\} *CONFIG_MQ_IOSCHED_DEFAULT_ADIOS/d
/^#\{0,1\} *CONFIG_NTSYNC/d
/^CONFIG_LSM=/s|,baseband_guard||g
/^CONFIG_LSM=/s|baseband_guard,||g
/^CONFIG_LSM=/s|"baseband_guard"|""|g
s|^CONFIG_DEFAULT_TCP_CONG="bbr3"$|CONFIG_DEFAULT_TCP_CONG="cubic"|
s|^CONFIG_LOCALVERSION=".*-4k"$|CONFIG_LOCALVERSION="-4k"|
