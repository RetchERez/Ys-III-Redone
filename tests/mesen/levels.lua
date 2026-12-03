local ram=emu.memType.snesWorkRam
local test=emu.read(0x2d61,emu.memType.snesPrgRom)==0x0a
local f=assert(io.open([[@@WORK@@/level-cpu-]]..tostring(test)..'.csv','w'))
local cases={{1,99,1,1},{1,100,2,2},{1,399,2,3},{1,400,2,4},{1,6000,2,9},
 {14,65534,15,15},{14,65535,15,16},{15,65535,16,16},{16,65535,16,16}}
local i=0
f:write('starting_level,xp,final_level,expected,max_hp,stack_ok,mode_ok\n')
emu.addMemoryCallback(function()
 i=i+1
 local c=cases[i]
 if not c then f:close();emu.stop(0);return end
 emu.write(0x1293,c[1],ram)
 emu.write(0x1299,c[2]%256,ram)
 emu.write(0x129a,math.floor(c[2]/256),ram)
end,emu.callbackType.exec,0x00800b)
emu.addMemoryCallback(function()
 local c=cases[i]
 local level=emu.read(0x1293,ram)
 local hp=emu.read(0x1295,ram)
 local expected=c[test and 4 or 3]
 local s=emu.getState()
 local stackok=s['cpu.sp']==0x1fff
 local modeok=(s['cpu.ps'] & 0x30)==0x20
 local hpExpected=emu.read(0x2df1+expected,emu.memType.snesPrgRom)
 f:write(table.concat({c[1],c[2],level,expected,hp,tostring(stackok),tostring(modeok)},',')..'\n')
 if level~=expected or not stackok or not modeok or hp~=hpExpected then f:close();emu.stop(1) end
end,emu.callbackType.exec,0x00800f)
